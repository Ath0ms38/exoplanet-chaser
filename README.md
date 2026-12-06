# exohunter — chasseur d'exoplanètes Gaia DR4 × TESS

exohunter vérifie des **candidats** planètes en transit en combinant les données du satellite TESS et la quatrième publication de Gaia (DR4, 2 décembre 2026). Il ne produit jamais de « découverte » : il calcule des tests, les range dans une base de données et présente un classement argumenté, que des personnes relisent.

La spécification complète est dans [`architecture-chasseur-exoplanetes.md`](architecture-chasseur-exoplanetes.md).

> **État actuel (6 décembre 2026)** : tous les modules sont écrits et testés hors ligne (117 tests, dont 5 sur de vraies données). Le pipeline a tourné sur de vraies données Gaia DR4 et TESS ; les résultats sont résumés dans « Résultats » ci-dessous. Avant de croire un résultat réel, lire la section « Ce qui reste à vérifier ».

## Résultats (6 décembre 2026)

Ce sont des **candidats et des contrôles, pas des découvertes**. Les chiffres viennent des fichiers de `reports/`, produits par les scripts de `studies/`.

1. **Relevé des TOI par l'astrométrie Gaia DR4** ([`reports/releve_toi_astrometrie.md`](reports/releve_toi_astrometrie.md)) : 8 candidats TESS (TOI-933.01, 4807.01, 2605.01, 454.01, 6806.01, 2596.01, 5394.01, 6225.01) ont un compagnon de masse stellaire dans les orbites Gaia ; aucune nouvelle planète.
2. **Étude inverse** (prédire des transits TESS à partir des orbites astrométriques Gaia, [`reports/faisabilite_astrometrie_transit.md`](reports/faisabilite_astrometrie_transit.md)) : résultat négatif ; avec DR4, trop peu de transits attendus dans les données TESS.
3. **Les 362 nouveaux candidats à transit de Gaia DR4** (Binnenfeld et al. 2026, arXiv:2612.03385 ; liste reconstituée dans [`data/reference/gaia_dr4_new_362.csv`](data/reference/gaia_dr4_new_362.csv) par `studies/make_list_362.py`) :
   - vérification rapide dans TESS à la période Gaia ([`reports/gaia362_verification_rapide.csv`](reports/gaia362_verification_rapide.csv)) : 78 vus par TESS (33 à la période Gaia exacte), 145 absents malgré un signal attendu, 102 sans courbe TESS, 35 non concluants, 2 erreurs. Défaut connu : des effets de début et de fin de secteur peuvent imiter un transit isolé ;
   - dispersion des vitesses radiales Gaia ([`reports/gaia362_vitesses_gaia.csv`](reports/gaia362_vitesses_gaia.csv)) : étalonnée sur 319 étoiles à planète confirmée, elle ne permet de conclure que pour les étoiles brillantes (erreurs par époque < 5 km/s) ; au-delà, un « excès » apparaît aussi chez les vraies étoiles à planète ;
   - comparaison avec un travail public indépendant (`studies/gaia_transits/compare_community.py`).
4. **Candidat TIC 388560514 = Gaia-TROI-00943** (Gaia DR4 2008099972007162368) : transit trouvé par Gaia, revu dans TESS (secteurs 16, 17, 24). Période 2,756 j, rayon ≈ 1,0 R_J autour d'une étoile de type solaire. Il réussit les tests pair/impair, éclipse secondaire, forme en V, densité stellaire, LEO-Vetter et les deux tests au niveau des pixels (imagettes FFI TESScut, cible préférée à 54 voisines). Il n'apparaît dans aucun catalogue consulté (TOI, CTOI, exoplanet.eu, SIMBAD, VSX, binaires TESS et Gaia). **Limites** : masse non mesurée (naine brune ou petite étoile possibles), champ stellaire dense, TRICERATOPS en cours, aucune observation de suivi. Non soumis à ExoFOP.

## Installation

Il faut [uv](https://docs.astral.sh/uv/) et Git.

```sh
uv sync --all-groups                                     # le minimum
uv sync --all-groups --extra vetting --extra agents      # + LEO-Vetter, TRICERATOPS, agents Claude
```

## Étape 1 : confirmer le schéma réel de Gaia DR4

Toute valeur que l'on n'a pas pu confirmer vaut `null` dans `configs/`, avec la mention « À VÉRIFIER ». Tant qu'une valeur nécessaire vaut `null`, la commande concernée s'arrête avec un message clair au lieu de deviner.

1. `uv run exohunter schema` écrit [`docs/gaia_dr4_schema.md`](docs/gaia_dr4_schema.md) (toutes les tables et colonnes DR4). Le journal [`docs/verification_2026-12-05.md`](docs/verification_2026-12-05.md) dit ce qui est confirmé et ce qui manque.
2. **À fournir** : la liste des 362 nouveaux candidats (table de l'article de Binnenfeld et al. 2026), en CSV avec une colonne `source_id`, indiquée dans `configs/campaigns/gaia_dr4_new_362.yaml` (`query.id_list`). En attendant, la campagne `gaia_dr4_transits` (les 1 007 candidats de transit Gaia) fonctionne.
3. Valider ces changements avec Git : chaque résultat enregistre la version du code.

## Étape 2 : lancer le pipeline

Tout d'un coup :

```sh
uv run exohunter run --campaign gaia_dr4_transits --limit 10
```

Ou étape par étape (même ordre que `run`) :

| Commande | Ce qu'elle fait |
| --- | --- |
| `ingest` | liste des candidats, `gaia_source`, séries photométriques Gaia (en cache) |
| `crossmatch` | étoile Gaia ↔ cible TESS (TIC), par identifiant puis par position |
| `tess` | courbes de lumière et fichiers de pixels TESS (MAST, en cache) |
| `detect` | recherche du transit dans TESS : à la période Gaia et ses alias, puis recherche complète, puis transit unique |
| `vet-gaia` | tests Gaia : RUWE et orbites, vitesses radiales, photocentre, couleur, voisines |
| `vet-tess` | tests TESS : pair/impair, éclipse secondaire, forme en V, centroïde, LEO-Vetter ; `--triceratops` en plus (lent, réseau) |
| `characterize` | ajustement du transit (batman + emcee) : rayon, densité, température, cohérence |
| `novelty` | le candidat est-il déjà connu ? (ExoFOP TOI/CTOI, exoplanet.eu, Gaia, SIMBAD, VSX, binaires TESS) |
| `combine` | probabilité calibrée avec intervalle (nécessite l'ensemble de référence, ci-dessous) |
| `verdict` | statut final selon la règle de `configs/thresholds.yaml` |
| `agents` | synthèse et contre-expertise rédigées par Claude (payant, facultatif) |
| `report site` | site HTML des résultats |

Chaque commande accepte `--campaign`, et la plupart `--cand EH-000001` (un candidat) ou `--limit N`. Un test qui ne peut pas être calculé (service indisponible, trop peu de données) vaut « non concluant » ou « non applicable », avec la raison ; il n'est jamais inventé.

### Ensemble de référence (pour `combine`)

La probabilité calibrée s'apprend sur des TOI dont on connaît la nature (planètes confirmées CP/KP, faux positifs FP) :

```sh
uv run exohunter ingest --campaign tess_reference
uv run exohunter run --campaign tess_reference          # mêmes tests sur la référence
uv run exohunter run --campaign gaia_dr4_transits --reference tess_reference
```

Sans référence, aucun candidat ne peut être « candidat robuste » : il reste « à suivre ».

## Étape 3 : lire les résultats

- `site/index.html` : tableau de tous les candidats (filtres, tri), s'ouvre dans un navigateur sans serveur. Chaque candidat a sa fiche (`site/candidates/EH-….html`) : graphiques, tous les tests avec leurs valeurs, nouveauté, textes des agents.
- Statuts finaux :
  - **candidat_robuste** : aucun test critique en échec et probabilité calibrée haute (borne basse ≥ 0,7) ;
  - **faux_positif_probable** : un test critique en échec, ou probabilité basse ;
  - **non_detecte_tess** : le transit n'apparaît pas dans TESS ;
  - **a_suivre** : tout le reste.
- `site/exports/` : `catalog.csv` (tout), `ctoi_draft.csv` et `note_draft.md` (**brouillons** ; lire `ctoi_draft_LISEZMOI.txt`).
- `reports/` : rapport de croisement et rapports de validation (`uv run exohunter validate injection|gaia|calibration`).
- Toutes les valeurs sont dans `data/results/exohunter.duckdb`, avec l'exécution (`run_id`) et la version du code qui les ont produites. Une nouvelle exécution n'efface rien : la base garde l'historique et affiche la plus récente.

## Agents Claude (facultatif, payant)

`exohunter agents` (ou `run --agents`) fait rédiger par Claude (`claude-opus-5-5`) une synthèse par candidat, puis une contre-expertise sceptique.

- **Aucun chiffre écrit par le modèle** : l'agent cite les valeurs par des marqueurs (`{{metric:M-…}}`) que le code remplace par la valeur de la base. Un texte qui contient un chiffre écrit à la main est rejeté et n'est pas affiché.
- Accès : `ant auth login   # ou définir ANTHROPIC_API_KEY`. Si Claude Code signale que sa propre connexion (`/login`) expire ou a expiré, refaire `/login` avant de continuer ; sinon Claude Code peut basculer sur cette connexion sans demander, ce qui envoie la conversation à l'organisation Console et la lui facture.
- Si `claude-opus-5-5` est surchargé, l'API peut répondre avec un autre modèle (`agents.fallbacks: default` dans `configs/thresholds.yaml` ; mettre `null` pour l'interdire). Le modèle réellement utilisé est enregistré avec chaque texte.
- Budget par candidat : `agents.max_iterations` et `agents.max_output_tokens_total`. Chaque appel est journalisé (table `agent_log`).

`exohunter mcp` lance un serveur MCP local en lecture seule sur la base, pour interroger les résultats depuis Claude Code : `claude mcp add exohunter -- uv run --directory "$PWD" exohunter mcp`.

## Ce qui reste à vérifier (avant tout résultat réel)

- La liste des 362 (étape 1).
- **DataLink Gaia** (séries astrométriques, vitesses radiales, photométrie G/BP/RP) : fonctionne depuis le 6 décembre 2026 avec `DATA_STRUCTURE=DATAMODEL_STANDARD` (l'ancienne valeur `INDIVIDUAL` est refusée). Colonnes confirmées sur les fichiers réels de HAT-P-25 (49 vitesses valides, 78 époques astrométriques, 79 mesures G). Comme prévu, le photocentre est presque toujours « non applicable » (2 époques en transit pour HAT-P-25).
- Le test du photocentre utilise un modèle astrométrique simplifié (5 paramètres) ; sa puissance réelle se mesure avec `validate gaia`.
- Le format du dépôt CTOI d'ExoFOP (`ctoi_draft.csv`) : à comparer au modèle officiel avant tout dépôt manuel.
- **La période Gaia DR4 est souvent un alias** (7 planètes connues sur 9 lors de l'essai réel). Quand TESS voit un signal significatif à une autre période, c'est la période TESS qui sert aux tests ; la fiche du candidat le signale.
- Le test du centroïde est un centroïde pondéré par le flux : près d'une voisine plus brillante, il est biaisé vers elle et vaut alors « non concluant ». Le test `source_psf` (ajustement de PSF sur l'image de différence) le complète.
- Étoiles observées seulement dans les images plein champ (FFI) : les tests au niveau des pixels utilisent des imagettes TESScut (`tess.ffi_cutouts`) ; l'ouverture donnée à TRICERATOPS est un disque approché (`tess.cutout_aperture_radius_px`), pas l'ouverture exacte de QLP.
- Services : la NASA Exoplanet Archive refuse les clients automatiques (remplacée par exoplanet.eu) ; le site principal du CDS répondait 404 le 6 décembre 2026 (VizieR passe par le miroir de Harvard, réglage `novelty.vizier_server` ; SIMBAD passe par les miroirs de `novelty.simbad_servers`, dont simbad.idia.ac.za).

## Règles importantes

- Les fichiers téléchargés vont dans `data/raw/`, une seule fois, avec leur empreinte SHA-256 ; ils ne sont jamais modifiés. `EXOHUNTER_OFFLINE=1` interdit tout accès réseau (seul le cache est lu).
- Une commande refuse de tourner si le code a des modifications non validées dans Git (option `--allow-dirty` pour forcer ; les résultats sont alors marqués `-dirty`).
- Les seuils sont dans `configs/thresholds.yaml` (`frozen: false` tant qu'ils ne sont pas pré-enregistrés).
- Rien n'est envoyé automatiquement à ExoFOP, arXiv ou Zenodo.

## Pour les développeurs

```sh
uv run ruff check . && uv run ruff format --check . && uv run mypy src && uv run pytest
```

Les tests tournent hors ligne (accès réseau bloqué) sur des données simulées, dont un parcours complet `ingest → report site`, et sur de petits extraits de vraies données dans `tests/fixtures/real/` (HAT-P-25, TOI-5330, une variable par rotation ; provenance et empreintes dans `provenance.json`, régénérables avec `extract.py`).

## Licence

Code sous licence MIT (voir [`LICENSE`](LICENSE)). Les données Gaia (ESA) et TESS (MAST) gardent leurs propres conditions d'utilisation et de citation.
