# Vérifications sur l'archive Gaia DR4 — 5 décembre 2026

Ce journal consigne ce qui a été vérifié en interrogeant l'archive réelle (règle 2), et ce qui reste à vérifier. Les chiffres ci-dessous viennent des requêtes citées, pas d'un modèle de langage.

## Schéma

`exohunter schema` a lu `TAP_SCHEMA.columns` : **120 tables, 5 459 colonnes** sous `gaiadr4.*` (voir [gaia_dr4_schema.md](gaia_dr4_schema.md)).

- Le VOTable binaire de l'archive contient des caractères non ASCII dans des champs `char`, qu'astropy ne sait pas lire. Le pipeline demande donc `FORMAT=votable_plain` (XML TABLEDATA). Le premier fichier binaire reste dans `data/raw/gaia/tap_schema/gaiadr4.vot`, sans être réutilisé (règle 3 : pas de modification).
- L'archive renvoie certains noms de colonnes en majuscules (`SOURCE_ID`). Le pipeline les met en minuscules à la lecture.

## Tables utiles

| Table | Constat |
| --- | --- |
| `gaiadr4.vari_planetary_transit` | 1 007 lignes (`SELECT COUNT(*)`). Colonnes : `source_id`, `solution_id`, `transit_period` (d), `transit_reference_time` (d), `transit_depth` (mmag), `transit_duration` (d), `num_in_transit`. |
| `gaiadr4.gaia_exoplanet_candidates` | Colonnes : `source_id`, `gaia_candidate_id` (Gaia-TROI/ASOI/RVOI-…), `gaia_confirmed_id`, `known_system`, `origin`, `solution_type`, `comments`. La jointure avec `vari_planetary_transit` donne 1 010 lignes pour 1 007 sources. |
| `gaiadr4.all_source_photometry` | Statistiques par source seulement (moyennes, nombres d'époques, indices de variabilité) ; **pas de séries par époque**. |
| `gaiadr4.dr3_neighbourhood` | Existe : `source_id`, `dr3_source_id`, `angular_distance` (mas), `magnitude_difference`, `proper_motion_propagation`, `probable_match`. |

Statistiques de `vari_planetary_transit` : `transit_reference_time` entre 2 331,3 et 3 161,8 j ; `transit_period` entre 0,50 et 96,1 j ; `num_in_transit` moyen 13,1, minimum 3.

## Origine des dates

La documentation DR4 (page `vari_planetary_transit` et page `epoch_photometry`) donne : « Barycentric JD in TCB − 2 455 197.5 (day) ». Les valeurs de `transit_reference_time` (2016-05 à 2018-08 avec cette origine) tombent bien dans la fenêtre d'observation 2014-07 → 2020-01. `gaia.time_zero_point_jd = 2455197.5`.

## Sélection des 362 nouveaux candidats

Aucune colonne ne marque le groupe de l'article. Essais (jointure `vari_planetary_transit` × `gaia_exoplanet_candidates`) :

| Filtre | Sources |
| --- | --- |
| `known_system = ''` | 490 |
| … et `comments` ≠ `REJECTED` | 414 |
| … et `comments` vide (ni REJECTED ni REVIEW) | 411 |

L'article (Binnenfeld et al. 2026) obtient 448 − 86 = 362 avec son propre croisement avec les catalogues de transits publiés ; la page ESA annonce 488 nouvelles détections. **La liste des 362 doit venir de la table de l'article** (CDS ou annexe), fournie en CSV via `query.id_list`.

## Photométrie par époque (DataLink)

Documentation DR4 : produit `EPOCH_PHOTOMETRY`, `RELEASE=Gaia DR4`, une ligne par passage dans le champ, colonnes par bande (`g_obs_time`, `g_mag`, `g_flux`, `bp_*`, `rp_*`, drapeaux `transit_proc_flags`, `phot_ccd_proc_flags`) ; un flux rejeté vaut NaN. Limite : 50 sources par appel en anonyme.

**Non vérifié en direct** : le serveur `https://gea.esac.esa.int/data-server/data` a coupé la connexion (`Connection reset by peer`) deux fois, en appel direct et via astroquery. Le code DataLink suit la documentation et est testé hors ligne ; il reste à le valider sur une vraie réponse (format zip ou VOTable, noms exacts des colonnes).

## Essai réel de la phase 0 (campagne P2, 10 sources)

- `exohunter ingest --campaign gaia_dr4_transits --limit 10 --no-epochs` : liste (1 007 lignes, 10 retenues), `gaia_source` (10 lignes), 10 candidats enregistrés ; `t0` converti en BJD_TDB.
- Même commande avec `EXOHUNTER_OFFLINE=1` : mêmes fichiers, mêmes empreintes, 0 nouveau candidat.
- `exohunter crossmatch` : 10 / 10 `unique`, séparations 0,001–0,004″ après propagation J2017,5 → J2000, |ΔG| ≤ 0,014 mag.
- Exécutions marquées `uncommitted-dirty` : le dépôt n'avait encore aucun commit.

## Séries astrométriques et vitesses radiales (DataLink, documentation)

Modèles de données lus dans la documentation DR4 (pas encore sur une vraie réponse) :

- `EPOCH_ASTROMETRY` : une ligne par passage, tableaux de 10 CCD (SM, AF1–AF9) : `obs_time_tcb`, `centroid_pos_al`, `centroid_pos_error_al`, `scan_pos_angle`, `parallax_factor_al`, `used_by_agis_al`, avec `ra0`/`dec0` de référence et `obs_time_bary_corr`.
- `EPOCH_PARAMETERS_RVS_SINGLE` : `obs_time_rv`, `radial_velocity`, `radial_velocity_error`, `rv_validity_flag`, bits `rv_invalid_reason`.

Nouvel essai DataLink le 5 décembre 2026 au soir : connexion encore coupée (`curl` code 56). Dans le pipeline, un échec DataLink rend les tests concernés « non concluants » (raison écrite dans `notes`) sans arrêter l'étape ; il en va de même si une requête TAP groupée ou un catalogue de nouveauté ne répond pas. Une table ou une colonne absente du schéma reste une erreur bloquante (problème de configuration, pas de service).

## Premier essai complet sur données réelles (5–6 décembre 2026, 10 sources de la campagne P2)

Les 10 premières sources de `vari_planetary_transit` (par `source_id`) ; TESS : 3 à 8 secteurs par étoile (1,7 Go en cache).

**Périodes.** La recherche complète TESS retrouve la période publiée de 8 des 9 planètes connues de l'échantillon (HAT-P-25 : 3,65278 j contre 3,65281 ; HAT-P-52 : 2,75358 contre 2,7536 ; HAT-P-47 : 4,7322 contre 4,73217 ; TOI-4535 : 4,09847 contre 4,09847 ; TOI-3675, TOI-3682, TOI-5330, CTOI 343813363.01). L'exception est le système multiple TOI-6293 (13,37 j et 405 j). **La période `transit_period` de Gaia DR4 est un alias pour 7 de ces 9 planètes** (ex. HAT-P-25 : 0,65926 j dans DR4) ; l'ingestion recopie fidèlement l'archive (contrôlé sur le fichier brut). Une hypothèse d'alias dû au balayage de Gaia (≈ 63 j) n'explique que 1 ou 2 cas : non retenue.

**Corrections faites à la suite de l'essai.**
- La recherche guidée « réussissait » à des alias de la mauvaise période Gaia (morceaux de transits repliés). La recherche complète TESS tranche désormais quand elle voit un signal significatif (SDE ≥ 9) ; l'éphéméride retenue est enregistrée (test `tess_ephemeris`) et sert aux tests suivants, y compris au repliement des données Gaia.
- Test pair/impair : faux échec sur TOI-5330 (3,5 σ) dû au mélange de secteurs de profondeurs différentes (SPOC, TESS-SPOC, QLP) ; secteur par secteur, la différence change de signe (0,2 σ une fois combinée). Le test compare maintenant pairs et impairs dans chaque secteur.
- Centroïde : les décalages étaient moyennés en pixels alors que l'orientation change d'un secteur à l'autre ; ils sont maintenant combinés sur le ciel (est, nord). TOI-5330 garde un décalage de 13″ vers le sud-ouest dans les 4 secteurs (4,3 σ), dans la direction d'une voisine 20 fois plus brillante (G = 9,6, à 45″) : biais probable du centroïde pondéré par le flux. Un décalage dirigé vers une voisine plus brillante donne désormais « non concluant » ; un ajustement de PSF serait nécessaire pour trancher.
- Recherche complète TLS : limitée à 40 jours et parallélisée (≈ 26 s par étoile au lieu de plus de 10 min).
- DataLink : disjoncteur après 2 échecs par étape.

**Caractérisation.** HAT-P-25 b : Rp/R★ = 0,129, b = 0,48, i = 87,2°, Rp = 1,26 R_J, Teq = 1 142 K ; densité stellaire ajustée compatible avec Gaia (0,4 σ). Valeurs publiées citées de mémoire, à vérifier : Rp/R★ ≈ 0,128, i ≈ 87,6°, Rp ≈ 1,19 R_J, Teq ≈ 1 180 K.

**Nouveauté.** EH-000003 (aucun transit dans TESS, LEO-Vetter : fausse alarme) est une variable par rotation dans VSX : le « transit » Gaia est probablement dû aux taches stellaires.

**Services (6 décembre 2026).** DataLink Gaia : connexion toujours coupée. NASA Exoplanet Archive : page Cloudflare (HTTP 403) pour les clients automatiques ; non contourné. CDS : `vizier.cds.unistra.fr` et `simbad.cds.unistra.fr` répondent 404 à toutes les pages ; VizieR passe par le miroir officiel `vizier.cfa.harvard.edu` (réglage `novelty.vizier_server`), le miroir SIMBAD ne répond pas.

**Remplacement de la NASA Exoplanet Archive** par exoplanet.eu (TAP de l'Observatoire de Paris, `http://voparis-tap-planeto.obspm.fr/tap/sync`, table `exoplanet.epn_core` ; HTTPS refusé par ce serveur). Schéma lu dans `TAP_SCHEMA` (`target_name`, `star_name`, `ra`, `dec`, `period`, `detection_type`, `publication_status`). Essai sur les 10 sources : HAT-P-25 b, HAT-P-47 b, HAT-P-52 b, K2-30 b (= TOI-4535) et TOI-3682 Ab retrouvées avec leurs périodes publiées.

## Reste à vérifier

- Liste des 362 (table de l'article).
- Réponse réelle de DataLink (`EPOCH_PHOTOMETRY`, `EPOCH_ASTROMETRY`, `EPOCH_PARAMETERS_RVS_SINGLE`), noms exacts des colonnes BP/RP, puis porte « 3 périodes à 0,1 % ».
- Voie de croisement par identifiants (`dr3_neighbourhood` → `gaiadr3.dr2_neighbourhood` → TIC) : écrite et testée hors ligne, pas encore lancée sur l'archive.
- Format du dépôt CTOI d'ExoFOP et noms des colonnes du CSV des CTOI.
- Volume total des tables par époque (« 62 To » non trouvé).

## DataLink Gaia réparé (6 décembre 2026)

La cause des échecs n'était pas une panne : le serveur répond désormais par une erreur 500 dont le message dit « The 'INDIVIDUAL' data structure has been deprecated - use 'DATAMODEL_STANDARD' instead » (même réponse pour DR3). Avec `DATA_STRUCTURE=DATAMODEL_STANDARD` (réglage `gaia.epoch_photometry.datalink_data_structure`), les trois produits répondent en VOTable en 30 à 40 s.

Colonnes lues sur les fichiers réels de HAT-P-25 (source 111322601672419712) :

- `EPOCH_PHOTOMETRY` : une ligne par passage, `g_obs_time`, `g_mag`, `bp_obs_time`, `bp_mag`, `rp_obs_time`, `rp_mag` (et flux, drapeaux). Confirme la configuration.
- `EPOCH_ASTROMETRY` : une ligne par passage, tableaux par CCD (`obs_time_tcb` en ns, `centroid_pos_al`, `centroid_pos_error_al`, `scan_pos_angle`, `used_by_agis_al`) ; `ra0`/`dec0` sont des paramètres de la table et non des colonnes.
- `EPOCH_PARAMETERS_RVS_SINGLE` : `obs_time_rv`, `radial_velocity`, `radial_velocity_error`, `rv_validity_flag`.

Résultats des tests Gaia sur HAT-P-25 à la période TESS : vitesses radiales « réussi » (49 mesures valides, compagnon de plus de 0,0062 masse solaire exclu à 95 %) ; photocentre « non applicable » (2 époques en transit) ; couleur « réussi » (profondeurs G, BP, RP compatibles). Ces fichiers servent de tests (`tests/fixtures/real/`).
