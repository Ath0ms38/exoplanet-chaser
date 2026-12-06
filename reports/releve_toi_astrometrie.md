# Relevé : astrométrie Gaia DR4 guidée par le transit, TOI d'ExoFOP

Généré par `studies/transit_astrometry/summarise_survey.py` depuis `reports/releve_toi_astrometrie.csv` (méthode : `reports/faisabilite_astrometrie_transit.md`).

- TOI sélectionnés : 714 ; ajustés : 686.
- hôte DR4 non identifié : 28
- Signal significatif (orbite au transit au-dessus de tous les essais au hasard, probabilité de fausse alarme ≤ 1/2 000) : **22**. Fausses alarmes attendues sur 686 essais à ce seuil : environ 0.3.
- Forme de l'orbite : inconnue : 536 ; exoplanet.eu : 133 ; Gaia : 17 (Gaia : orbite DR4 publiée à la période du transit ; exoplanet.eu : excentricité publiée ; inconnue : loi d'excentricité de Kipping 2013).

## Par statut ExoFOP (TFOPWG)

Masse limite « sûre » : borne à 95 % pour la pire excentricité jusqu'à 0,5 quand la forme de l'orbite est inconnue.

| statut | ajustés | signal significatif | masse limite sûre < 13 MJ | < 80 MJ (pas une étoile) |
|---|---|---|---|---|
| PC | 336 | 4 | 64 | 298 |
| CP | 243 | 3 | 43 | 232 |
| FP | 38 | 8 | 2 | 18 |
| KP | 30 | 0 | 3 | 29 |
| FA | 19 | 0 | 4 | 13 |
| APC | 19 | 7 | 2 | 10 |
| -- | 1 | 0 | 0 | 1 |

## Signaux significatifs

M : médiane et intervalle à 68 % (mélange des formes d'orbite) ; M circ. : modèle circulaire seul ; e : forme la mieux ajustée.

Compagnon lumineux : éclipse secondaire répétée dans TESS, à une phase quelconque (significativité > seuil calibré) ; la masse « compagnon sombre » ne vaut alors pas.

| TOI | statut | Gaia DR4 | G | RUWE | P (j) | Δχ² | essais | forme de l'orbite | e | M circ. (MJ) | M (MJ) | compagnon lumineux (σ ; phase ; prof. sec./prim.) | orbites DR4 publiées |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2605.01 | APC | 5546354572312740352 | 11.5 | nan | 20.60 | 4028.4 | 2200 | Gaia DR4 AstroSpectroSB1+OrbitalAlternative | 0.36 | 125 | 136 (131–141) | non (2 ; 0.54 ; 0.03) | OrbitalAlternative P=20.60 j e=0.33; AstroSpectroSB1 P=20.60 j e=0.36 |
| 1897.02 | FP | 548075249022607744 | 10.6 | nan | 48.53 | 2001.9 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.23 | 255 | 281 (267–296) | oui (655 ; 0.37 ; 7.78) | Orbital P=48.51 j e=0.23; OrbitalAlternative P=48.51 j e=0.23; SB1 P=48.56 j e=0.21 |
| 1897.01 | FP | 548075249022607744 | 10.6 | nan | 48.53 | 1996.5 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.23 | 260 | 281 (267–296) | oui (38 ; 0.63 ; 0.05) | Orbital P=48.51 j e=0.23; OrbitalAlternative P=48.51 j e=0.23; SB1 P=48.56 j e=0.21 |
| 933.01 | PC | 5499342375670742784 | 11.1 | nan | 88.94 | 1832.1 | 2200 | Gaia DR4 AstroSpectroSB1+OrbitalAlternative | 0.49 | 248 | 341 (322–361) | non (4 ; 0.77 ; 0.06) | AstroSpectroSB1 P=88.84 j e=0.49; OrbitalAlternative P=88.89 j e=0.47 |
| 5394.01 | APC | 623779716969345920 | 8.4 | nan | 15.19 | 1763.9 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.29 | 362 | 405 (382–429) | non (2 ; 0.40 ; 0.03) | Orbital P=15.19 j e=0.28; SB1 P=15.19 j e=0.29; OrbitalAlternative P=15.19 j e=0.28 |
| 454.01 | APC | 4850983630314360576 | 10.8 | 1.42 | 18.08 | 1218.2 | 2200 | Gaia DR4 OrbitalAlternative | 0.53 | 90 | 166 (154–179) | non (3 ; 0.93 ; 0.02) | OrbitalAlternative P=18.08 j e=0.53 |
| 1141.01 | FP | 1710280239538684928 | 9.3 | nan | 16.95 | 1145.9 | 2200 | Gaia DR4 AstroSpectroSB1+OrbitalAlternative | 0.31 | 388 | 419 (389–449) | oui (399 ; 0.46 ; 0.04) | AstroSpectroSB1 P=16.95 j e=0.31; OrbitalAlternative P=16.95 j e=0.30 |
| 4807.01 | PC | 5587000905841875456 | 12.7 | nan | 17.69 | 1050.7 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.62 | 96 | 356 (329–385) | non (3 ; 0.74 ; 0.14) | SB1 P=17.69 j e=0.62; Orbital P=17.69 j e=0.54; OrbitalAlternative P=17.69 j e=0.54 |
| 793.01 | FP | 5268632812887773184 | 11.4 | nan | 54.66 | 718.1 | 2200 | Gaia DR4 AstroSpectroSB1 | 0.66 | 95 | 148 (136–160) | non (3 ; 0.71 ; 0.13) | AstroSpectroSB1 P=54.61 j e=0.66 |
| 6225.01 | APC | 2877080501466010240 | 14.4 | 1.59 | 8.56 | 617.1 | 2200 | Gaia DR4 OrbitalAlternative | 0.12 | 517 | 526 (464–594) | non (4 ; 0.09 ; 0.24) | OrbitalAlternative P=8.55 j e=0.12 |
| 6806.01 | APC | 6524854122121032576 | 11.9 | nan | 23.25 | 576.6 | 2200 | Gaia DR4 Orbital+OrbitalAlternative+SB1 | 0.12 | 139 | 140 (128–154) | oui (25 ; 0.52 ; 0.06) | Orbital P=23.26 j e=0.12; SB1 P=23.25 j e=0.07; OrbitalAlternative P=23.26 j e=0.12 |
| 5575.01 | PC | 1724291831608394624 | 15.4 | nan | 32.07 | 363.7 | 2200 | Gaia DR4 Orbital+OrbitalAlternative | 0.17 | 60 | 65 (57–73) | non (1 ; 0.76 ; 0.05) | Orbital P=32.05 j e=0.18; OrbitalAlternative P=32.05 j e=0.17 |
| 2596.01 | APC | 3103479218458131072 | 11.5 | nan | 16.27 | 292.0 | 2200 | Gaia DR4 Orbital+OrbitalAlternative | 0.32 | 244 | 273 (234–315) | non (4 ; 0.95 ; 0.37) | Orbital P=16.28 j e=0.32; OrbitalAlternative P=16.28 j e=0.32 |
| 1830.01 | FP | 1295674883108568704 | 7.4 | nan | 9.78 | 220.9 | 2200 | Gaia DR4 OrbitalAlternative+SB1 | 0.66 | 47 | 117 (100–133) | non (3 ; 0.24 ; 0.02) | OrbitalAlternative P=9.78 j e=0.00; Orbital P=16.67 j e=0.08; SB1 P=9.78 j e=0.66 |
| 2119.01 | CP | 1303675097215915264 | 11.5 | 1.18 | 7.20 | 217.6 | 2200 | Gaia DR4 OrbitalAlternative+SB1 | 0.30 | 53 | 73 (62–84) | non (6 ; 0.71 ; 0.02) | SB1 P=7.20 j e=0.36; OrbitalAlternative P=7.20 j e=0.30 |
| 6508.01 | CP | 3465796341653768192 | 15.8 | 1.17 | 18.99 | 206.1 | 2200 | inconnue (loi de Kipping 2013) | 0.05 | 74 | 74 (61–87) | non (7 ; 0.53 ; 0.04) | — |
| 1213.01 | FP | 5238090956866934656 | 11.2 | nan | 27.21 | 117.0 | 2200 | Gaia DR4 AstroSpectroSB1+OrbitalAlternative | 0.48 | 85 | 112 (90–133) | non (3 ; 0.79 ; 0.07) | AstroSpectroSB1 P=27.22 j e=0.48; OrbitalAlternative P=27.17 j e=0.49 |
| 694.01 | FP | 4664142756116074496 | 11.8 | nan | 48.05 | 98.0 | 2200 | Gaia DR4 AstroSpectroSB1 | 0.50 | 53 | 81 (64–98) | non (2 ; 0.21 ; 0.02) | AstroSpectroSB1 P=47.95 j e=0.50 |
| 1635.01 | FP | 1642301524402771200 | 14.7 | 1.05 | 34.93 | 37.2 | 2200 | inconnue (loi de Kipping 2013) | 0.30 | 42 | 50 (36–65) | oui (191 ; 0.75 ; 0.59) | — |
| 1278.01 | CP | 1867491607542113536 | 12.8 | 1.04 | 14.48 | 21.9 | 2200 | exoplanet.eu TOI-1278 b e=0.01 | 0.01 | 19 | 21 (13–29) | non (3 ; 0.49 ; 0.10) | — |
| 1433.01 | APC | 2057288892412649472 | 13.8 | 1.17 | 12.44 | 13.5 | 2200 | inconnue (loi de Kipping 2013) | 0.55 | 31 | 37 (21–54) | non (3 ; 0.08 ; 0.03) | — |
| 3485.02 | PC | 5839162215363809024 | 10.3 | 0.97 | 6.04 | 11.6 | 2200 | inconnue (loi de Kipping 2013) | 0.25 | 22 | 25 (14–39) | non (1 ; 0.55 ; 0.19) | — |

## À lire avec prudence

- Orbite vue par la tranche ; masse pour un compagnon sombre (une compagne lumineuse réduit le mouvement du photocentre : masse sous-estimée). Les bornes « pas une étoile » supposent elles aussi un compagnon sombre ; une compagne lumineuse se trahit en général par une éclipse secondaire, cherchée seulement pour les TOI avec un indice de mouvement.
- Erreurs multipliées par 2, facteur mesuré sur 146 binaires à éclipses réelles (`reports/controle6_binaires_sb1.csv`) : sans lui, les bornes à 95 % n'étaient vraies que dans 84 % des cas.
- Sans signal, la forme « la mieux ajustée » et la masse médiane n'ont pas de sens (le bruit favorise les orbites très allongées) : seules les bornes comptent.
- Orbites Gaia purement astrométriques : ω connu à 180° près ; les deux orientations sont gardées et pondérées par les mesures.
- Masse de l'étoile : ExoFOP (1 M☉ supposée si absente, colonne `mstar_assumed`).
- Un signal significatif dit que l'étoile bouge à la période du transit ; il ne dit pas à lui seul que l'objet en transit en est la cause (un autre compagnon de même période est peu probable mais possible).
