# Relevé : astrométrie Gaia DR4 guidée par le transit, TOI d'ExoFOP

**Résultat provisoire** : relevé en cours, étoiles déjà téléchargées seulement.

Généré par `studies/transit_astrometry/summarise_survey.py` depuis `reports/releve_toi_astrometrie_partiel.csv` (méthode : `reports/faisabilite_astrometrie_transit.md`).

- TOI sélectionnés : 714 ; ajustés : 464.
- mesures absentes : 222
- hôte DR4 non identifié : 28
- Signal significatif (orbite au transit au-dessus de tous les essais au hasard, probabilité de fausse alarme ≤ 1/2 000) : **15**. Fausses alarmes attendues sur 464 essais à ce seuil : environ 0.2.
- Forme de l'orbite : inconnue : 372 ; exoplanet.eu : 81 ; Gaia : 11 (Gaia : orbite DR4 publiée à la période du transit ; exoplanet.eu : excentricité publiée ; inconnue : loi d'excentricité de Kipping 2013).

## Par statut ExoFOP (TFOPWG)

Masse limite « sûre » : borne à 95 % pour la pire excentricité jusqu'à 0,5 quand la forme de l'orbite est inconnue.

| statut | ajustés | signal significatif | masse limite sûre < 13 MJ | < 80 MJ (pas une étoile) |
|---|---|---|---|---|
| PC | 233 | 1 | 69 | 215 |
| CP | 158 | 3 | 52 | 153 |
| KP | 29 | 0 | 5 | 29 |
| FP | 22 | 6 | 4 | 12 |
| FA | 11 | 0 | 4 | 7 |
| APC | 11 | 5 | 1 | 6 |

## Signaux significatifs

M : médiane et intervalle à 68 % (mélange des formes d'orbite) ; M circ. : modèle circulaire seul ; e : forme la mieux ajustée.

| TOI | statut | Gaia DR4 | G | RUWE | P (j) | Δχ² | essais | forme de l'orbite | e | M circ. (MJ) | M (MJ) | orbites DR4 publiées |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1897.02 | FP | 548075249022607744 | 10.6 | nan | 48.53 | 2001.9 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.23 | 255 | 281 (274–288) | Orbital P=48.51 j e=0.23; OrbitalAlternative P=48.51 j e=0.23; SB1 P=48.56 j e=0.21 |
| 1897.01 | FP | 548075249022607744 | 10.6 | nan | 48.53 | 1996.5 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.23 | 260 | 281 (273–288) | Orbital P=48.51 j e=0.23; OrbitalAlternative P=48.51 j e=0.23; SB1 P=48.56 j e=0.21 |
| 5394.01 | APC | 623779716969345920 | 8.4 | nan | 15.19 | 1763.9 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.29 | 362 | 405 (393–417) | Orbital P=15.19 j e=0.28; SB1 P=15.19 j e=0.29; OrbitalAlternative P=15.19 j e=0.28 |
| 454.01 | APC | 4850983630314360576 | 10.8 | 1.42 | 18.08 | 1218.2 | 2200 | Gaia DR4 OrbitalAlternative | 0.53 | 90 | 166 (160–172) | OrbitalAlternative P=18.08 j e=0.53 |
| 1141.01 | FP | 1710280239538684928 | 9.3 | nan | 16.95 | 1145.9 | 2200 | Gaia DR4 AstroSpectroSB1+OrbitalAlternative | 0.31 | 388 | 419 (404–434) | AstroSpectroSB1 P=16.95 j e=0.31; OrbitalAlternative P=16.95 j e=0.30 |
| 6225.01 | APC | 2877080501466010240 | 14.4 | 1.59 | 8.56 | 617.1 | 2200 | Gaia DR4 OrbitalAlternative | 0.12 | 517 | 526 (493–559) | OrbitalAlternative P=8.55 j e=0.12 |
| 5575.01 | PC | 1724291831608394624 | 15.4 | nan | 32.07 | 363.7 | 2200 | Gaia DR4 Orbital+OrbitalAlternative | 0.17 | 60 | 64 (61–68) | Orbital P=32.05 j e=0.18; OrbitalAlternative P=32.05 j e=0.17 |
| 2596.01 | APC | 3103479218458131072 | 11.5 | nan | 16.27 | 292.0 | 2200 | Gaia DR4 Orbital+OrbitalAlternative | 0.32 | 244 | 276 (257–295) | Orbital P=16.28 j e=0.32; OrbitalAlternative P=16.28 j e=0.32 |
| 1830.01 | FP | 1295674883108568704 | 7.4 | nan | 9.78 | 220.9 | 2200 | Gaia DR4 OrbitalAlternative+SB1 | 0.66 | 47 | 115 (107–124) | OrbitalAlternative P=9.78 j e=0.00; Orbital P=16.67 j e=0.08; SB1 P=9.78 j e=0.66 |
| 2119.01 | CP | 1303675097215915264 | 11.5 | 1.18 | 7.20 | 217.6 | 2200 | Gaia DR4 OrbitalAlternative+SB1 | 0.30 | 53 | 73 (67–79) | SB1 P=7.20 j e=0.36; OrbitalAlternative P=7.20 j e=0.30 |
| 6508.01 | CP | 3465796341653768192 | 15.8 | 1.17 | 18.99 | 206.1 | 2200 | inconnue (loi de Kipping 2013) | 0.05 | 74 | 73 (67–80) | — |
| 694.01 | FP | 4664142756116074496 | 11.8 | nan | 48.05 | 98.0 | 2200 | Gaia DR4 AstroSpectroSB1 | 0.50 | 53 | 79 (71–88) | AstroSpectroSB1 P=47.95 j e=0.50 |
| 1635.01 | FP | 1642301524402771200 | 14.7 | 1.05 | 34.93 | 37.2 | 2200 | inconnue (loi de Kipping 2013) | 0.30 | 42 | 52 (45–60) | — |
| 1278.01 | CP | 1867491607542113536 | 12.8 | 1.04 | 14.48 | 21.9 | 2200 | exoplanet.eu TOI-1278 b e=0.01 | 0.01 | 19 | 19 (15–24) | — |
| 1433.01 | APC | 2057288892412649472 | 13.8 | 1.17 | 12.44 | 13.5 | 2200 | inconnue (loi de Kipping 2013) | 0.55 | 31 | 34 (25–43) | — |

## À lire avec prudence

- Orbite vue par la tranche ; masse pour un compagnon sombre (une compagne lumineuse réduit le mouvement du photocentre : masse sous-estimée).
- Sans signal, la forme « la mieux ajustée » et la masse médiane n'ont pas de sens (le bruit favorise les orbites très allongées) : seules les bornes comptent.
- Orbites Gaia purement astrométriques : ω connu à 180° près ; les deux orientations sont gardées et pondérées par les mesures.
- Masse de l'étoile : ExoFOP (1 M☉ supposée si absente, colonne `mstar_assumed`).
- Un signal significatif dit que l'étoile bouge à la période du transit ; il ne dit pas à lui seul que l'objet en transit en est la cause (un autre compagnon de même période est peu probable mais possible).
