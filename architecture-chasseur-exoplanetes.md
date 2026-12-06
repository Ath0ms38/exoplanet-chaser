# Chasseur d'exoplanètes Gaia DR4 × TESS — spécification d'architecture

> Document destiné à un agent de code. Il décrit le contexte, le périmètre, l'architecture, les étapes, la validation de chaque étape, les critères de réussite et la restitution des résultats.
> Rédigé le 5 décembre 2026, trois jours après la publication de Gaia DR4 (2 décembre 2026).
> Révisé le 5 décembre 2026 : faits vérifiés sur les articles DR4 (arXiv 2612.*), les pages ESA et les dépôts des outils ; corrections du modèle de données et des étapes.
> Mise en œuvre le 5 décembre 2026 : modules 1 à 11 écrits et testés hors ligne sur données simulées. Écarts assumés : agents via l'API Messages plutôt que le Claude Agent SDK (contrôle du budget et journal de chaque appel) ; un service indisponible (DataLink, TAP, catalogue) rend les tests concernés « non concluants » au lieu d'arrêter l'étape ; tables `labels` et `agent_texts` ajoutées. Voir `docs/verification_2026-12-05.md` pour ce qui reste à vérifier sur les vraies données.

---

## 0. Règles pour l'agent de code (à lire en premier)

1. **Aucun chiffre scientifique ne vient d'un modèle de langage.** Chaque nombre affiché ou écrit (période, rayon, probabilité, métrique de test) est produit par du code, stocké en base avec sa provenance, et cité par son identifiant.
2. **Ne rien inventer sur les données.** Les noms de tables et de colonnes Gaia DR4 marqués `À VÉRIFIER` doivent être confirmés en interrogeant le schéma TAP de l'archive avant d'être codés. En cas de doute, le code échoue explicitement plutôt que de deviner.
3. **Données brutes immuables.** Tout fichier téléchargé est écrit une fois dans `data/raw/`, avec son empreinte SHA-256, et jamais modifié. Tout le reste se recalcule.
4. **Politesse envers les archives.** Requêtes source par source, cache local, file d'attente avec délai et reprise. Jamais de téléchargement massif des tables par époque (`all_source_astrometry`, `all_source_photometry`, `all_source_rvs` ; volume total de l'ordre de dizaines de To, chiffre exact `À VÉRIFIER`).
5. **Reproductibilité.** Graines aléatoires fixées, versions figées (`uv.lock`), chaque exécution enregistre la version du code (hash Git) dans ses résultats ; une exécution sur un arbre Git modifié est refusée sauf option explicite `--allow-dirty`, et le hash est alors suffixé `-dirty`.
6. **Vocabulaire.** Le système produit des **candidats**, jamais des « découvertes » ni des « planètes confirmées ».
7. **Rien ne sort sans humain.** Aucun envoi automatique vers ExoFOP, arXiv, Zenodo ou ailleurs. Le système prépare les fichiers ; une personne les relit et les envoie.
8. **Tests automatiques.** Chaque module a des tests `pytest` qui tournent hors ligne sur des fixtures (petits fichiers de données figés dans `tests/fixtures/`).
9. **Échelles de temps explicites.** Les dates Gaia sont en TCB, celles de TESS en TDB (BTJD = BJD_TDB − 2457000). Toute date passe par `src/exohunter/timescales.py` et est stockée en BJD_TDB ; aucune soustraction de constante ailleurs dans le code.

---

## 1. Contexte

### 1.1 Le problème scientifique

TESS a produit plus de 7 500 candidats planètes en transit (plus de 8 000 entrées sur ExoFOP ; le NASA Exoplanet Archive comptait 4 823 candidats TESS non confirmés au 8 octobre 2026), dont une grande partie n'est ni confirmée ni réfutée. Le goulot est la **vérification** : distinguer une vraie planète d'un faux positif (binaire à éclipses, binaire de fond mélangée à la cible, système triple, artefact instrumental). Les pixels de TESS mesurent 21″, donc une étoile voisine invisible peut produire le creux.

### 1.2 Ce que Gaia DR4 change

Gaia DR4 publie pour la première fois des **mesures époque par époque** sur 66 mois (juillet 2014 à janvier 2020) :

| Produit | Usage dans ce projet |
| --- | --- |
| `gaia_source` (~2 milliards des 2,8 milliards de sources, époque de référence J2017.5 TCB ; paramètres astrophysiques consolidés, colonnes exactes `À VÉRIFIER`) | RUWE, indicateurs de multiplicité, paramètres stellaires |
| `all_source_astrometry` (astrométrie par époque, 96 colonnes sur TAP ; contenu détaillé à lire dans `docs/gaia_dr4_schema.md`) | Test du photocentre pendant les transits ; orbites |
| Photométrie par époque G, BP, RP : **DataLink seulement** (produit `EPOCH_PHOTOMETRY`, `RELEASE=Gaia DR4`), une ligne par passage avec colonnes par bande (`g_obs_time`, `g_mag`, `bp_*`, `rp_*`), mesure rejetée = NaN ; la table TAP `all_source_photometry` ne contient que des statistiques par source. ~70 observations G par source en moyenne selon Binnenfeld 2026, 60,5 selon l'article de variabilité DR4 ; moins en BP et RP | Transits indépendants, chromaticité, allongement de la base de temps des éphémérides |
| Vitesses radiales par époque (`all_source_rvs`, G_RVS ≲ 14 ; près de la moitié marquées invalides ; **le nombre d'époques valides par source culmine à 2**) | Limite sur la masse d'un compagnon, pour une minorité de cibles brillantes |
| Orbites NSS, dont 150 830 solutions du pipeline exoplanètes (Sahlmann 2026) | Compagnons connus |
| `gaiadr4.gaia_exoplanet_candidates` (~9 600 candidats : ~8 200 astrométriques, 1 007 en transit, 40 en vitesse radiale ; méthode lisible dans le préfixe d'identifiant Gaia-ASOI / Gaia-TROI / Gaia-RVOI, colonne `À VÉRIFIER`) | Cibles et contrôle de nouveauté |
| `gaiadr4.vari_planetary_transit` (1 007 sources ; colonnes `transit_period` [j], `transit_reference_time` [BJD(TCB) − 2455197,5], `transit_depth` [mmag], `transit_duration` [j], `num_in_transit` : moyenne 13, minimum 3 ; **aucune colonne ne distingue les 362 nouveaux candidats**) | Source principale des populations P1 et P2 |
| `residual_image` (~7 millions de sources brillantes G < 13, moyennées sur les époques) | Voisins non catalogués |

Les noms de tables et de colonnes ci-dessus ont été confirmés sur le schéma réel de l'archive le 5 décembre 2026 (`exohunter schema`, `docs/gaia_dr4_schema.md` ; détails dans `docs/verification_2026-12-05.md`). Les dates par époque et `transit_reference_time` sont en **BJD(TCB) − 2455197,5** (documentation DR4) ; l'écart TDB − TCB vaut environ −20 s sur la période couverte.

Références clés :
- Binnenfeld et al. 2026, *Gaia Data Release 4: New transiting planet candidates and Gaia's view of known exoplanets*, A&A, doi:10.1051/0004-6361/202662746 (arXiv:2612.03385) — **362 nouveaux candidats de transit** (448 sources sans correspondance, dont 86 écartées après vérification), non validés ; 155 montrent des creux répétés dans les ouvertures TESS, dont 52 avec une période concordant à 0,1 % ; comparaison faite au niveau de l'ouverture. Note : la page ESA annonce 488 nouvelles détections de transit ; on retient le chiffre de l'article (362, repris par l'article de contenu DR4) et on signale l'écart.
- Gaia Collaboration, Ségransan et al. 2026, arXiv:2612.06171 — désert des naines brunes ; principal piège astrométrique : les « binaires jumelles ».
- Sahlmann et al. 2026, arXiv:2612.02820 — pipeline d'orbites astrométriques DR4 (150 830 solutions).
- Blomme et al. 2026, arXiv:2612.04042 — vitesses radiales par époque DR4.
- Gaia Collaboration 2026, arXiv:2612.06191 — contenu et propriétés de DR4 (noms des tables, époques, résolution).
- Outils existants à réutiliser : LEO-Vetter (Kunimoto et al. 2025, AJ 170, 280, arXiv:2509.10619 ; DOI `À VÉRIFIER` ; licence GPL-3.0), TRICERATOPS (Giacalone et al. 2021, doi:10.3847/1538-3881/abc6af), `lightkurve`, `wotan`, `transitleastsquares`.
- Scores existants : ExoMiner++ sur les données TESS 2 min (Valizadegan et al. 2025, arXiv:2502.09790) et ExoMiner++ 2.0 sur les FFI (arXiv:2601.14877) ; emplacement de téléchargement des catalogues `À VÉRIFIER`.

### 1.3 La thèse du projet

Construire un **vérificateur et caractériseur de candidats de transit** qui ajoute une couche de tests Gaia DR4 aux tests TESS classiques, calcule l'orbite et la taille des candidats, et présente à l'utilisateur un classement argumenté. Une couche d'agents IA orchestre le travail et rédige les dossiers, sans jamais produire de chiffres.

---

## 2. Périmètre

### 2.1 Populations traitées (dans l'ordre de priorité)

| Priorité | Population | Taille | Source |
| --- | --- | --- | --- |
| P1 | Nouveaux candidats de transit Gaia DR4 (Binnenfeld 2026) | 362 | Liste de l'article (table CDS ou annexe, `À VÉRIFIER`) fournie en CSV (`query.id_list`), éphémérides lues dans `gaiadr4.vari_planetary_transit`. La sélection n'est pas reproductible depuis l'archive seule : `gaia_exoplanet_candidates.known_system` vide donne 490 sources, 414 sans `comments = REJECTED`, 411 sans REJECTED ni REVIEW |
| P2 | Tous les candidats en transit de Gaia DR4 | 1 007 | `gaiadr4.vari_planetary_transit` (toutes les lignes) |
| P3 | Candidats TESS non résolus (TOI statut PC, CTOI) | Plusieurs milliers | Tables ExoFOP (CSV publics) |
| P4 | Monotransits et duotransits TESS publiés | ~100 | Listes publiées (ex. Hawthorn et al. 2024) |
| P5 | Candidats astrométriques Gaia DR4 (recherche de transit TESS) | ~8 200 | `gaiadr4.gaia_exoplanet_candidates` |

**Portée attendue des tests Gaia selon la population.** Avec ~70 époques G, le nombre d'époques en transit vaut environ `70 × D / P`, soit ~2 pour un candidat TESS typique (P = 3 j, D = 2,5 h). Les tests du module 5 seront donc le plus souvent `not_applicable` pour P3 et P4 ; ils sont pleinement utiles pour P1 et P2 (transits détectés par Gaia, donc assez d'époques en transit par construction). Le test des vitesses radiales ne s'applique qu'à une minorité de cibles brillantes avec assez d'époques valides.

Le système doit être **générique** : toute entrée avec un identifiant Gaia DR4 ou un TIC, et au moins une éphéméride ou une fenêtre de recherche, est traitable. Les populations sont des « campagnes » configurées dans `configs/campaigns/*.yaml`.

### 2.2 Dans le périmètre

- Ingestion et cache des données Gaia DR4, TESS, ExoFOP.
- Registre unifié des candidats avec croisement Gaia DR4 ↔ TIC.
- Détection et récupération du transit dans TESS.
- Batterie de tests de vérification TESS et Gaia DR4.
- Caractérisation : orbite, rayon, température, masse ou limite de masse.
- Combinaison probabiliste calibrée.
- Contrôle de nouveauté.
- Couche d'agents (orchestrateur, contradicteur).
- Restitution : dossiers HTML par candidat, tableau de bord, exports CSV et CTOI.

### 2.3 Hors périmètre (v1)

- Observations au sol, vitesses radiales sol, imagerie haute résolution.
- Toute affirmation de confirmation planétaire.
- Soumission automatique vers ExoFOP ou ailleurs.
- Entraînement d'un nouveau réseau de neurones profond sur les courbes TESS (on réutilise les scores publiés des catalogues ExoMiner++ 2 min et FFI, voir §1.2).
- Téléchargement complet d'une table Gaia volumineuse.

---

## 3. Architecture

### 3.1 Vue d'ensemble

```mermaid
flowchart TB
  subgraph Sources
    G[Gaia DR4 - archive ESA]
    T[TESS - MAST]
    C[Catalogues - ExoFOP, SIMBAD, VSX, NASA Exoplanet Archive]
  end
  subgraph Pipeline_deterministe
    M1[1 Ingestion et cache]
    M2[2 Registre des candidats]
    M3[3 Detection TESS]
    M4[4 Tests TESS]
    M5[5 Tests Gaia DR4]
    M6[6 Caracterisation orbite et taille]
    M7[7 Combinaison probabiliste]
  end
  subgraph Agents
    A1[8 Orchestrateur]
    A2[9 Contradicteur]
    A3[10 Controle de nouveaute]
  end
  R[11 Restitution - dossiers, tableau de bord, exports]
  H{Relecture humaine}
  G --> M1
  T --> M1
  C --> M1
  M1 --> M2
  M2 --> M3
  M3 --> M4
  M3 --> M5
  M3 --> M6
  M4 --> M7
  M5 --> M7
  M6 --> M7
  A1 -. pilote .-> M2
  M7 --> A1
  A1 --> A2
  A1 --> A3
  A1 --> R
  M7 --> R
  R --> H
```

Principe central : **le pipeline calcule, les agents raisonnent**. Les agents lisent la base de métriques et appellent des outils d'une liste blanche ; ils n'écrivent ni chiffre ni seuil.

### 3.2 Arborescence du dépôt

La racine du dépôt est le dossier `exoplanet-chaser/` ; le paquet Python s'appelle `exohunter` (disposition `src/`).

```
exoplanet-chaser/
├── pyproject.toml
├── uv.lock
├── README.md
├── architecture-chasseur-exoplanetes.md
├── .github/workflows/ci.yml
├── docs/
│   └── gaia_dr4_schema.md        # généré au premier lancement
├── reports/                      # rapports de validation des phases (HTML)
├── configs/
│   ├── default.yaml              # chemins, seuils, budgets
│   ├── thresholds.yaml           # seuils figés (pré-enregistrés)
│   └── campaigns/
│       ├── gaia_dr4_new_362.yaml
│       ├── gaia_dr4_transits.yaml
│       ├── tess_toi_pc.yaml
│       └── reference_sets.yaml
├── src/exohunter/
│   ├── ingest/                   # module 1
│   │   ├── gaia.py               # TAP, DataLink, cache
│   │   ├── tess.py               # lightkurve, TESScut
│   │   └── catalogs.py           # ExoFOP, SIMBAD, VSX, NEA
│   ├── registry/                 # module 2
│   │   ├── crossmatch.py
│   │   └── models.py             # Candidate, Ephemeris
│   ├── detect/                   # module 3
│   ├── vet_tess/                 # module 4
│   ├── vet_gaia/                 # module 5
│   │   ├── rv_fold.py
│   │   ├── photocenter_fold.py
│   │   ├── chromatic.py
│   │   └── neighbours.py
│   ├── characterize/             # module 6
│   ├── combine/                  # module 7
│   ├── agents/                   # modules 8 à 10
│   │   ├── mcp_server.py         # outils exposés aux agents
│   │   ├── orchestrator.py
│   │   ├── skeptic.py
│   │   └── novelty.py
│   ├── report/                   # module 11
│   │   ├── dossier.py
│   │   ├── dashboard.py
│   │   └── templates/
│   ├── store.py                  # DuckDB + Parquet
│   ├── timescales.py             # conversions TCB/TDB, BJD, BTJD
│   ├── gaia_period.py            # recherche BLS minimale (porte de la phase 0)
│   └── cli.py                    # point d'entrée `exohunter`
├── tests/
│   ├── fixtures/
│   └── test_*.py
├── data/                         # ignoré par Git
│   ├── raw/
│   ├── interim/
│   ├── reference/                # jeux de référence figés (section 6.1)
│   └── results/
└── site/                         # tableau de bord HTML généré
```

### 3.3 Pile technique

| Besoin | Choix |
| --- | --- |
| Langage | Python ≥ 3.11, dépendances gérées par `uv` |
| Interface en ligne de commande | `typer` |
| Accès aux données | `astroquery` (Gaia TAP + DataLink, MAST), `lightkurve`, `pyvo` |
| Stockage | Parquet (fichiers) + DuckDB (requêtes) |
| Signal TESS | `wotan`, `transitleastsquares`, `numpy`, `astropy` |
| Vérification existante | LEO-Vetter (+ `transit-diffImage` pour les tests pixels), TRICERATOPS (via une enveloppe, voir module 4) |
| Ajustement de transit | `batman` + `emcee` (ou `juliet`) |
| Combinaison | `scikit-learn` ou `xgboost`, `MAPIE` (prédiction conforme) |
| Pipeline | Étapes de la CLI + colonne `status` en base jusqu'à la phase 2 ; Snakemake ensuite si le volume l'exige |
| Agents | SDK `anthropic` (API Messages, `claude-opus-5-5`, boucle d'outils écrite à la main et journalisée dans `agent_log`) ; les mêmes outils, en lecture seule, exposés par un serveur MCP local (`exohunter mcp`) |
| Restitution | Jinja2 + Plotly (HTML statique, fonctionne sans serveur) |
| Qualité | `pytest`, `ruff`, `mypy` |

### 3.4 Modèle de données

Toutes les tables vivent dans `data/results/exohunter.duckdb`.

**`runs`** — une ligne par exécution d'une étape : `run_id` (PK, `R-<horodatage>-<hash court>`), `stage`, `campaign`, `code_version`, `config_hash`, `started_at`, `finished_at`.

**`stars`** — une ligne par étoile (plusieurs candidats peuvent partager une étoile : TOI .01, .02…)

| Colonne | Type | Description |
| --- | --- | --- |
| `star_id` | TEXT PK | Identifiant interne stable (`ST-000001`) |
| `gaia_dr4_id` | BIGINT | Identifiant Gaia DR4 (source de référence) |
| `ra`, `dec` | DOUBLE | Position à l'époque J2017.5 (TCB) |
| `pmra`, `pmdec`, `parallax` | DOUBLE | Pour la propagation des positions |
| `phot_g_mean_mag` | DOUBLE | |

Les grandeurs propres à l'étoile (RUWE, paramètres stellaires) sont des `metrics` rattachées au `star_id`, pas copiées dans chaque candidat.

**`candidates`** — une ligne par candidat

| Colonne | Type | Description |
| --- | --- | --- |
| `cand_id` | TEXT PK | Identifiant interne stable (`EH-000001`) |
| `star_id` | TEXT FK | Étoile hôte supposée |
| `campaign` | TEXT | Campagne d'origine |
| `source_ref` | TEXT | Origine (article, table, DOI) |
| `period_in`, `t0_in`, `depth_in`, `duration_in` | DOUBLE | Éphéméride d'entrée si connue (`t0_in` en BJD_TDB) |
| `status` | TEXT | `new`, `ingested`, `crossmatched`, `detected`, `vetted`, `characterized`, `scored`, `reviewed` |
| `created_at`, `updated_at` | TIMESTAMP | |

**`crossmatch`** — correspondances Gaia DR4 ↔ TIC, toutes conservées

| Colonne | Type | Description |
| --- | --- | --- |
| `star_id` | TEXT FK | |
| `tic_id` | BIGINT | Identifiant TIC proposé (NULL si aucune correspondance) |
| `method` | TEXT | `id` (chaîne d'identifiants) ou `position` |
| `sep_arcsec` | DOUBLE | Séparation après propagation |
| `delta_mag` | DOUBLE | Écart de magnitude (G vs. GAIAmag du TIC) |
| `rank` | INTEGER | 1 = meilleure correspondance |
| `flag` | TEXT | `unique`, `ambiguous`, `missing` |
| `run_id` | TEXT FK | |

**`metrics`** — une ligne par résultat de test ou de calcul et par exécution

| Colonne | Type | Description |
| --- | --- | --- |
| `metric_id` | TEXT | Identifiant cité dans les dossiers (`M-EH-000001-rv_fold-K_max`) |
| `run_id` | TEXT FK | Exécution qui l'a produit ; clé primaire = (`metric_id`, `run_id`) |
| `cand_id` | TEXT FK | NULL pour une grandeur d'étoile |
| `star_id` | TEXT FK | |
| `module` | TEXT | `vet_tess`, `vet_gaia`, `characterize`… |
| `test` | TEXT | Nom du test |
| `name` | TEXT | Nom de la grandeur |
| `value`, `err_lo`, `err_hi` | DOUBLE | Valeur et incertitudes |
| `unit` | TEXT | Unité astropy |
| `verdict` | TEXT | `pass`, `fail`, `inconclusive`, `not_applicable` |
| `figure_path` | TEXT | Figure associée |
| `inputs_hash` | TEXT | Empreinte des données d'entrée |
| `code_version` | TEXT | Hash Git |
| `computed_at` | TIMESTAMP | |

La vue `metrics_latest` garde, pour chaque `metric_id`, la ligne de l'exécution la plus récente ; les dossiers citent `metric_id` et affichent le `run_id` dans la provenance. Une nouvelle exécution n'écrase jamais une ancienne.

**`scores`** — sortie du module 7 : `cand_id`, `p_planet`, `p_interval_lo`, `p_interval_hi`, `model_version`, `features_hash`, `run_id`.

**`verdicts`** — statut final : `cand_id`, `final_status` (`robust_candidate`, `likely_false_positive`, `undetermined`), `rule_version`, `justifying_metrics` (liste de `metric_id`), `run_id`. La règle qui produit ce statut à partir de `p_planet` et des verdicts de tests est écrite dans `configs/thresholds.yaml`, jamais dans le code.

**`novelty`** — `cand_id`, `catalog`, `match_id`, `separation_arcsec`, `status` (`known_planet`, `known_toi`, `known_eb`, `none`), `checked_at`.

**`agent_log`** — chaque appel d'outil par un agent : entrée, sortie, durée, jetons.

### 3.5 Interface commune d'un test

```python
@dataclass(frozen=True)
class TestResult:
    test: str
    metrics: list[Metric]  # au moins une valeur chiffrée
    verdict: Literal["pass", "fail", "inconclusive", "not_applicable"]
    figure_path: Path | None
    notes: str  # texte court, généré par le code, pas par un LLM


class VettingTest(Protocol):
    name: str
    version: str

    def applies_to(self, cand: Candidate, ctx: DataContext) -> bool: ...
    def run(self, cand: Candidate, ctx: DataContext, thresholds: Thresholds) -> TestResult: ...
```

Chaque test est une fonction pure de ses entrées : mêmes données et mêmes seuils donnent le même résultat. Les seuils sont lus dans `configs/thresholds.yaml`, jamais codés en dur.

---

## 4. Description des modules

### Module 1 — Ingestion et cache

- `ingest/gaia.py` : requêtes TAP asynchrones par lots de source_id ; séries par époque (astrométrie, photométrie, vitesses radiales) par TAP sur les tables `all_source_*` ou par DataLink selon ce que l'archive offre (`À VÉRIFIER`). Découvrir et consigner les noms exacts des tables et colonnes DR4 dans `docs/gaia_dr4_schema.md` au premier lancement (`exohunter schema`), en interrogeant `TAP_SCHEMA`. Toute colonne requise absente fait échouer la commande avec un message explicite.
- `ingest/tess.py` : courbes SPOC 2 min, TESS-SPOC et QLP pour les FFI, fichiers de pixels (TPF) ou découpes TESScut.
- `ingest/catalogs.py` : tables ExoFOP TOI et CTOI, NASA Exoplanet Archive, SIMBAD, VSX, catalogue des binaires à éclipses TESS.
- Cache : chemin déterministe par source et produit, empreinte SHA-256, horodatage, URL d'origine (fichier `.meta.json` à côté de chaque fichier). Avec `EXOHUNTER_OFFLINE=1`, une absence dans le cache est une erreur, jamais un téléchargement.

### Module 2 — Registre et croisement

- Lecture d'une campagne → insertion dans `candidates`.
- Croisement Gaia DR4 ↔ TIC, en deux voies :
  1. **Par identifiants** (prioritaire) : le TIC v8 stocke l'identifiant Gaia DR2 (colonne `GAIA`). Chaîne : `gaiadr4.dr3_neighbourhood` (DR4 → DR3, existe, colonnes `source_id`, `dr3_source_id`, `probable_match`…), puis `gaiadr3.dr2_neighbourhood` (DR3 → DR2), puis le TIC. Pas encore branchée en phase 0 ; la voie par position suffit pour la porte.
  2. **Par position** (repli) : propager les positions avec les mouvements propres de J2017.5 (DR4) vers J2000 (époque des positions du TIC) ; rayon de recherche et écart de magnitude maximal configurables.
- Résultat dans la table `crossmatch` : toutes les correspondances sont gardées, classées ; statut `unique`, `ambiguous` (plusieurs correspondances plausibles) ou `missing`.

### Module 3 — Détection TESS

- Nettoyage : masque de qualité, détendance `wotan` (biweight, fenêtre ≥ 3 × durée attendue).
- Si une éphéméride d'entrée existe : recherche guidée autour de la période d'entrée et de ses alias (P/2, 2P, P/3, 3P).
- Sinon : recherche `transitleastsquares` complète.
- Mode monotransit : recherche d'événements isolés (filtre adapté sur les résidus).
- Sorties : période, T0, profondeur, durée, SNR, nombre de transits, secteurs utilisés.

### Module 4 — Tests TESS

| Test | Principe | Échec typique |
| --- | --- | --- |
| Pair/impair | Profondeurs des transits pairs et impairs | Binaire à éclipses à 2P |
| Éclipse secondaire | Creux à la phase 0,5 | Binaire à éclipses |
| Forme en V | Rapport entrée/sortie sur durée totale | Binaire rasante |
| Centroïde par image de différence | Décalage du centre de lumière en transit | Voisin à plus d'un pixel |
| LEO-Vetter | Batterie flux + pixels (tests pixels via `transit-diffImage`, TESS seulement) | Systématiques, voisins |
| TRICERATOPS | FPP et NFPP avec les voisins issus de Gaia DR4 | Scénarios de mélange |

**Note TRICERATOPS.** L'outil construit sa liste de voisins à partir du TIC (lui-même fondé sur Gaia DR2), dans un rayon de 10 pixels TESS ; il n'accepte pas de liste de voisins fournie de l'extérieur, et sa méthode `add_star(ID, Tmag, bound)` place l'étoile ajoutée à la position de la cible. Pour utiliser les voisins DR4 à leurs vraies positions, écrire une enveloppe (`vet_tess/triceratops_dr4.py`) qui remplace la table des voisins et leurs coordonnées pixels après l'initialisation, et la tester contre le comportement par défaut sur une cible sans voisin nouveau. Travail de la phase 1.

**Note licence.** LEO-Vetter est sous GPL-3.0 : le dépôt en tient compte s'il est un jour distribué.

### Module 5 — Tests Gaia DR4 (cœur de la nouveauté)

Pour chaque test : nombre d'époques Gaia en transit attendu `N_in ≈ N_obs × D / P` (D = durée, P = période), calculé sur les vraies dates des époques converties en BJD_TDB (règle 9). Si `N_in` est inférieur au seuil configuré, le verdict est `not_applicable`.

1. **Indicateurs statiques** : RUWE, indicateurs de pics multiples, présence d'une solution NSS. Indicatif seulement, jamais rédhibitoire seul.
2. **Vitesses radiales repliées** (`rv_fold.py`) : ne garder que les vitesses par époque marquées valides ; si leur nombre est inférieur au seuil configuré, verdict `not_applicable` (cas le plus fréquent : en DR4 le nombre d'époques valides par source culmine à 2). Sinon, replier sur l'éphéméride TESS, ajuster une sinusoïde à phase fixée, en déduire K (ou une limite supérieure K_max), puis la masse du compagnon en résolvant numériquement la **fonction de masse complète** :
   `(M_c sin i)³ / (M_* + M_c)² = P K³ (1 − e²)^(3/2) / (2πG)`, avec e = 0 par défaut et sin i ≈ 1 (transit).
   L'approximation `M_c ≪ M_*` est interdite ici, car elle est fausse justement dans le cas recherché (compagnon stellaire). Échec si la borne inférieure de la masse compatible dépasse le seuil stellaire configuré.
3. **Photocentre replié** (`photocenter_fold.py`) : comparer la position le long du balayage pendant et hors transit. Pour un voisin non séparé à une distance ρ et un creux de profondeur δ, déplacement attendu `Δθ ≈ ρ × δ`. Tester la significativité contre la distribution hors transit ; tenir compte de l'angle de balayage de chaque époque. Le test ne vaut que pour des voisins non résolus par Gaia ; DR4 ne donne pas de séparation limite unique (selon la séparation et l'angle de balayage, une paire peut être résolue, partiellement résolue ou mélangée). Le domaine de validité est donc **mesuré en phase 2**, pas supposé.
4. **Chromaticité** (`chromatic.py`) : profondeur en BP contre RP sur les époques en transit ; une différence significative au-delà de l'effet d'assombrissement centre-bord signale une binaire mélangée de couleur différente.
5. **Voisins et images résiduelles** (`neighbours.py`) : liste des sources DR4 dans l'ouverture TESS, flux de contamination, signalement des structures dans l'image résiduelle ; alimente TRICERATOPS.

### Module 6 — Caractérisation (orbite et taille)

| Grandeur | Méthode |
| --- | --- |
| Éphéméride (P, T0) et prochains transits | Ajustement joint TESS + époques photométriques Gaia (base 2014–2026) ; propagation des incertitudes pour les 2 années suivantes |
| Rp/R*, a/R*, b, i | Ajustement `batman` + MCMC `emcee`, assombrissement centre-bord à prior selon Teff et log g |
| R* , M*, Teff | Paramètres astrophysiques Gaia DR4 (`À VÉRIFIER`), sinon TIC |
| Rayon planétaire | `Rp = (Rp/R*) × R*` |
| Densité stellaire depuis le transit | `ρ* = (3π / (G P²)) × (a/R*)³` |
| Température d'équilibre | `Teq = Teff × sqrt(R* / (2a)) × (1 − A)^(1/4)`, albédo A paramétrable (défaut 0,3) |
| Masse | Limite supérieure via le test 2 du module 5 ; masse via l'orbite astrométrique Gaia si une solution existe (sensibilité surtout entre 300 et 3 000 jours) ; ajustement joint astrométrie + transit (le transit impose i ≈ 90°) |

**Tests de cohérence produits par ce module** (versés dans `metrics` comme des tests) :
- `rp_too_large` : rayon planétaire au-delà du seuil configuré (proposé : 2 rayons de Jupiter) → probable étoile.
- `density_mismatch` : écart entre ρ* du transit et ρ* de Gaia au-delà de N sigma → probable voisin ou mauvaise étoile hôte.
- `period_alias` : la période Gaia et la période TESS ne concordent que sur un alias.

### Module 7 — Combinaison probabiliste

- Entrées : métriques des modules 4, 5, 6 (et score ExoMiner++ s'il existe pour la cible).
- Modèle : gradient boosting, calibration isotonique, intervalles par prédiction conforme.
- Entraînement : jeux de référence (section 6.1), séparation par étoile, validation croisée.
- Sorties : `p_planet` et intervalle ; importance des variables globale et par candidat.

### Module 8 — Agent orchestrateur

- Outils MCP exposés (liste blanche) : `list_candidates`, `get_candidate`, `run_stage(stage, cand_id)`, `get_metrics(cand_id)`, `render_dossier(cand_id)`, `search_novelty(cand_id)`.
- Tâches : planifier les étapes par candidat, relancer une étape en échec, rédiger la synthèse du dossier.
- Contraintes : ne peut pas modifier `thresholds.yaml` ni écrire dans `metrics` ; plafond d'itérations et de jetons par candidat (configurable).
- Chaque nombre du texte rédigé est écrit sous la forme `{{metric:M-…}}` et remplacé par le moteur de rendu ; un vérificateur bloque tout dossier contenant un nombre non lié à une métrique.

### Module 9 — Agent contradicteur

- Reçoit le dossier, liste les scénarios de faux positif encore plausibles, peut demander des tests supplémentaires parmi un menu fixe.
- Ne peut pas changer un verdict ; son avis est ajouté au dossier dans une section « Objections ».

### Module 10 — Contrôle de nouveauté

- Requêtes réelles (jamais de mémoire) : ExoFOP TOI et CTOI, NASA Exoplanet Archive, tables Gaia DR3 et DR4, listes de Binnenfeld 2026, SIMBAD, VSX, catalogue des binaires TESS ; recherche ADS ou arXiv par position et identifiants.
- Sortie dans la table `novelty`, avec liens vers les sources.

### Module 11 — Restitution

Voir la section 7.

---

## 5. Étapes du projet, validation et critères de passage

Chaque phase se termine par une **porte** : la phase suivante ne commence pas tant que ses critères ne sont pas remplis. Les seuils chiffrés ci-dessous sont des **cibles proposées** ; l'utilisateur les valide ou les ajuste, puis on les fige dans `configs/thresholds.yaml` avant la phase 4.

### Phase 0 — Socle et prise en main des données (≈ 1 semaine)

Travail :
- Dépôt Git, squelette, CI (`pytest`, `ruff`, `mypy`), CLI `exohunter`.
- Module 1 minimal sur 10 sources ; documentation du schéma DR4 réel dans `docs/gaia_dr4_schema.md`.
- `timescales.py` : conversion des dates Gaia (TCB) en BJD_TDB, testée.
- Module 2 sur les 362 candidats.
- `gaia_period.py` : recherche de période minimale (BLS d'`astropy`, `BoxLeastSquares`) sur la photométrie G par époque, autour de la période publiée. Ce n'est pas le module 5 : cela sert seulement à valider l'ingestion des séries et la conversion des dates.

Validation :
- `exohunter ingest --campaign gaia_dr4_new_362 --limit 10` télécharge, met en cache et relit sans réseau au second lancement (`EXOHUNTER_OFFLINE=1`), avec les mêmes empreintes.
- Croisement Gaia ↔ TIC : rapport `reports/crossmatch_362.html` listant correspondances, ambiguïtés et absences.
- Reproduction de 3 candidats de Binnenfeld 2026 : leurs périodes retrouvées par `exohunter gaia-period` à partir des époques DR4, comparées à la période de `vari_planetary_transit`.

Critères de passage :
- 100 % des 362 candidats ont un statut de croisement explicite (unique, ambigu ou absent).
- Les 3 périodes reproduites concordent à 0,1 % près avec l'article.
- Tests unitaires verts hors ligne.

### Phase 1 — Pipeline TESS et jeux de référence (≈ 2 semaines)

Travail :
- Modules 3 et 4.
- Construction des jeux de référence (section 6.1).
- Orchestrateur minimal (lance les étapes, pas de rédaction).

Validation :
- Sur les planètes de référence : période retrouvée, profondeur cohérente.
- Sur les faux positifs de référence : taux de rejet par test et combiné.
- Courbes d'injection-récupération (profondeur × période) publiées dans `reports/injection_tess.html`.

Critères de passage (cibles proposées) :
- Période retrouvée à 0,1 % près pour ≥ 95 % des planètes de référence avec ≥ 2 transits TESS.
- Au moins 90 % des planètes de référence conservées par les tests TESS.
- Taux de rejet des faux positifs de référence mesuré et documenté (aucune cible fixée avant mesure).

### Phase 2 — Tests Gaia DR4 et mesure de leur puissance (≈ 2 semaines)

Travail :
- Module 5 complet.
- Simulations : injection de transits et de binaires mélangées dans des séries Gaia réelles (même échantillonnage, même bruit).

Validation :
- Pour chaque test Gaia : courbe de puissance (taux de détection d'un faux positif) en fonction de la magnitude, de la profondeur, de la période et de la séparation ρ.
- Application aux jeux de référence : séparation planètes / faux positifs, test par test.

Critères de passage :
- Chaque test Gaia a un domaine de validité documenté (magnitudes, profondeurs, séparations).
- Un test qui ne sépare pas mieux que le hasard sur les références est désactivé et le rapport l'indique.
- Le test de vitesses radiales rejette les binaires de masse stellaire de référence **dans son domaine** (nombre d'époques valides ≥ seuil, G_RVS ≲ 14 ; cible proposée : ≥ 90 %). Le rapport donne la taille de ce domaine : on s'attend à ce qu'il soit petit.

### Phase 3 — Caractérisation et combinaison (≈ 1 à 2 semaines)

Travail :
- Modules 6 et 7.

Validation :
- Planètes de référence : rayons et périodes comparés aux valeurs du NASA Exoplanet Archive.
- Combinaison : courbe de fiabilité (calibration), couverture empirique des intervalles conformes.

Critères de passage (cibles proposées) :
- Rayon planétaire compatible à 2 sigma avec la valeur publiée pour ≥ 80 % des planètes de référence.
- Couverture des intervalles conformes à ± 3 points du niveau nominal.
- Apport de la couche Gaia mesuré : performance avec et sans les tests du module 5.

### Phase 4 — Campagne sur les 362 candidats (≈ 2 semaines)

Travail :
- Pré-enregistrement : figer `thresholds.yaml`, étiquette Git, archive prête pour un dépôt Zenodo daté. Le dépôt lui-même est fait par une personne (règle 7).
- Exécution complète, module 10 (nouveauté), modules 8 et 11 (dossiers et tableau de bord).
- Relecture humaine de tous les candidats classés en tête.

Validation :
- Aucun dossier ne passe le vérificateur de nombres s'il contient un chiffre non lié.
- Chaque candidat a un statut de nouveauté issu de requêtes réelles.

Critères de réussite :
- 362 dossiers générés, un statut final par candidat (`candidat robuste`, `faux positif probable`, `indéterminé`) avec la liste des tests qui le justifient.
- Export CSV du catalogue et fichier au format CTOI prêts pour relecture.
- Brouillon de note de recherche généré à partir des tables (aucun chiffre saisi à la main).

### Phase 5 — Extension (après la campagne)

- Agent contradicteur (module 9).
- Campagnes P2 à P5 (section 2.1).
- Exécution périodique sur les nouveaux secteurs TESS.

Critère de passage pour chaque nouvelle campagne : mêmes contrôles qu'en phase 4, seuils inchangés ou nouvelle version pré-enregistrée.

---

## 6. Évaluation

### 6.1 Jeux de référence

| Jeu | Contenu | Source |
| --- | --- | --- |
| Positifs | TOI de statut CP ou KP | ExoFOP |
| Négatifs | TOI de statut FP ; binaires du catalogue TESS EB | ExoFOP, catalogue TESS EB |
| Référence Gaia | 436 sources du groupe « planètes connues » de Binnenfeld 2026 | Annexe de l'article (`À VÉRIFIER`) |
| Injections | Transits simulés dans des courbes TESS réelles ; binaires simulées sur des voisins réels ; mêmes simulations dans les séries Gaia | Générées par le code, graines fixées |

Séparation entraînement/test **par étoile**. Les jeux sont figés dans `data/reference/` avec leur date d'extraction.

### 6.2 Métriques suivies

- Taux de vraies planètes conservées, taux de faux positifs rejetés, par test et combinés.
- Courbe de fiabilité et score de Brier de `p_planet`.
- Couverture empirique des intervalles conformes.
- Apport de chaque test (ablation).
- Pour les agents : taux de dossiers bloqués par le vérificateur de nombres, jetons et itérations par candidat.

---

## 7. Restitution des résultats à l'utilisateur

L'utilisateur n'est pas développeur : tout doit se consulter dans un navigateur, sans serveur, en ouvrant `site/index.html`. Commande : `exohunter report --campaign <nom>`.

### 7.1 Tableau de bord de campagne (`site/index.html`)

1. **Entonnoir** : nombre de candidats à chaque étape (entrés, croisés, détectés dans TESS, survivants aux tests TESS, survivants aux tests Gaia, candidats robustes).
2. **Tableau des candidats** triable et filtrable : identifiant, TIC, Gaia DR4, période, rayon planétaire, Teq, `p_planet` avec intervalle, statut de nouveauté, verdict final, lien vers le dossier.
3. **Diagramme rayon–période** des candidats, couleur selon `p_planet`, avec les planètes connues en fond grisé.
4. **Matrice des tests** : candidats en lignes, tests en colonnes, cases colorées par verdict (pass, fail, inconclusif, non applicable).
5. **Panneau de validation** : métriques de la phase 1 à 3 (planètes conservées, faux positifs rejetés, calibration), pour que l'utilisateur sache à quel point se fier au classement.

### 7.2 Dossier par candidat (`site/candidates/EH-xxxxxx.html`)

1. **En-tête** : verdict, `p_planet` et intervalle, statut de nouveauté, une phrase de synthèse rédigée par l'agent (chiffres liés aux métriques).
2. **Identité** : identifiants, position, magnitude, paramètres stellaires et leur source.
3. **Signal TESS** : courbe complète, courbe repliée avec le modèle ajusté, transits pairs et impairs côte à côte, zone de l'éclipse secondaire.
4. **Pixels** : image de différence et décalage du centroïde, voisins Gaia superposés à l'ouverture TESS.
5. **Gaia DR4** : photométrie par époque repliée sur l'éphéméride TESS (G, BP, RP), vitesses radiales repliées avec la limite de masse, déplacement du photocentre en transit et hors transit.
6. **Caractérisation** : tableau des paramètres (P, T0, Rp, a, i, b, Teq, limite ou valeur de masse) avec incertitudes ; prochaines fenêtres de transit sur 12 mois.
7. **Tableau des tests** : nom, valeur, seuil, verdict, lien vers la figure.
8. **Objections** de l'agent contradicteur (phase 5).
9. **Provenance** : fichiers source, empreintes, version du code, date de calcul.

### 7.3 Exports

- `data/results/<campagne>/catalog.csv` : une ligne par candidat, toutes les grandeurs de la section 7.1.
- `data/results/<campagne>/ctoi_draft.csv` : brouillon au format CTOI d'ExoFOP (format exact `À VÉRIFIER` sur ExoFOP).
- `data/results/<campagne>/note_draft.md` : brouillon de note de recherche, tables et figures générées par le code.

---

## 8. Risques connus

| Risque | Parade dans le code |
| --- | --- |
| Peu d'époques Gaia en transit | Calcul de `N_in` et verdict `not_applicable` en dessous du seuil ; courbes de puissance en phase 2 |
| Peu de vitesses radiales valides (pic à 2 époques par source) | Seuil d'époques valides, verdict `not_applicable`, taille du domaine publiée |
| Mélange des échelles de temps (TCB, TDB, décalages) | Module unique `timescales.py`, tests dédiés, règle 9 |
| Voisins de TRICERATOPS issus du TIC (Gaia DR2) | Enveloppe qui injecte les voisins DR4, testée en phase 1 |
| Chiffres divergents entre sources (362 contre 488 nouveaux transits) | Citer l'article, signaler l'écart, ne coder que ce que l'archive renvoie |
| Binaires jumelles et orbites Gaia parasites | Reprendre les critères de qualité publiés (Ségransan 2026) ; tests sur binaires connues |
| Schéma DR4 mal connu | Découverte du schéma au premier lancement, échec explicite si une colonne manque |
| Limites de débit des archives | File d'attente, délais, reprise, cache |
| Erreurs des agents | Liste blanche d'outils, vérificateur de nombres, plafonds, journal complet |
| Concurrence scientifique | Livrer la phase 4 vite ; pré-enregistrement daté sur Zenodo |

---

## 9. Définition de « terminé » pour la v1

- [ ] Les phases 0 à 4 ont franchi leurs portes, avec les rapports de validation dans `reports/`.
- [ ] `exohunter run --campaign gaia_dr4_new_362` rejoue toute la campagne depuis le cache, sans réseau, et produit des résultats identiques.
- [ ] `site/index.html` s'ouvre dans un navigateur et contient le tableau de bord, les 362 dossiers et le panneau de validation.
- [ ] Les exports CSV, CTOI et le brouillon de note existent et n'ont pas été modifiés à la main.
- [ ] Le README explique en français, pour un non-développeur, comment installer, lancer une campagne et lire les résultats.
