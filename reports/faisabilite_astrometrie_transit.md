# Étude de faisabilité : astrométrie Gaia DR4 guidée par le transit

6 décembre 2026. Scripts : `studies/transit_astrometry/` ; modèle : `src/exohunter/vet_gaia/orbit.py` (tests : `tests/test_orbit.py`). Toutes les réponses des archives sont en cache dans `data/raw/` avec leur empreinte SHA-256. Les chiffres ci-dessous sont recopiés des sorties de ces scripts.

## L'idée

Gaia DR4 publie, pour toutes les étoiles, les mesures de position par passage (environ 55 à 115 passages en 5 ans, une coordonnée le long du balayage chacun). Une planète en transit fixe d'avance la période, l'instant de conjonction et l'inclinaison (≈ 90°) de l'orbite. Le mouvement de l'étoile qu'elle provoque se réduit alors à une oscillation sur une droite : **deux inconnues** (amplitude, orientation), au lieu des sept d'une recherche aveugle. Un signal trop faible pour la recherche d'orbites de Gaia peut ainsi être détecté, ou borné.

## Résultats

### Contrôle 1 — le modèle de mesure est juste

Sur 10 étoiles, l'ajustement à 5 paramètres (position, parallaxe, mouvement propre) des mesures par époque redonne la parallaxe et le mouvement propre du catalogue DR4 : écarts de 0,0 à 0,1 σ pour la parallaxe, au plus 0,5 σ pour le mouvement propre. Le χ² réduit vaut 0,90 à 1,42 : les erreurs publiées sont réalistes, à 20 % près.

### Contrôle 2 — le modèle d'orbite est juste

Sur 11 étoiles ayant une orbite astrométrique DR4 (périodes de 115 à 914 jours), l'ajustement des mesures par époque, période, excentricité et périastre fixés, redonne le demi-grand axe publié à 1–3 % près (par exemple 0,098 → 0,100 mas, 0,234 → 0,235 mas, 0,623 → 0,629 mas). L'instant de périastre `t_periastron` est compté depuis J2017,5 (l'époque de référence DR4) : cette origine ajuste nettement mieux que J2016,0 et J2010,0 pour 9 orbites sur 11 (Δχ² plus grand de 9 à environ 6 800) ; pour les deux autres (e = 0,32 et 0,16), les origines se valent (écarts de 2).

### Contrôle 3 — planètes et naines brunes en transit de masse connue (exoplanet.eu)

Sur 671 objets en transit dont la masse est publiée, **10 seulement** devraient produire un mouvement d'au moins 0,010 mas. Trois sont exclus : deux hôtes (TOI-201, TOI-2180) n'ont pas de parallaxe dans DR4, un hôte (TOI-4465) n'est pas retrouvé près de la position du catalogue.

| objet | G | P (j) | M publiée (MJ) | a₀ attendu (mas) | a₀ mesuré (mas) | Δχ² | M Gaia (MJ) | M 95 % (MJ) |
|---|---|---|---|---|---|---|---|---|
| TOI-1278 b | 12,8 | 14,48 | 18,5 | 0,040 | 0,041 ± 0,009 | 21,9 | 19,1 | 26,9 |
| TOI-7019 b | 13,1 | 48,26 | 61,3 | 0,039 | 0,061 ± 0,009 | 44,9 | 99,2 | 127,5 |
| Kepler-167 Ae | 14,0 | 1071,23 | 4,0 | 0,028 | 0,007 ± 0,010 | 0,5 | 1,0 | 4,1 |
| TOI-139 b | 10,1 | 11,07 | 6,6 | 0,018 | 0,011 ± 0,010 | 0,9 | 3,9 | 11,4 |
| TOI-5610 b | 15,9 | 7,95 | 40,4 | 0,016 | 0,042 ± 0,043 | 1,2 | 115,5 | 449,2 |
| K2-174 b | 12,0 | 19,56 | 8,6 | 0,015 | 0,020 ± 0,010 | 2,3 | 11,6 | 24,9 |
| K2-123 b | 14,1 | 30,95 | 8,9 | 0,014 | 0,027 ± 0,017 | 1,8 | 17,5 | 41,0 |

- **TOI-1278 b** (naine brune) : détectée, masse Gaia 19,1 MJ pour 18,5 MJ publiés. Ni dans les orbites DR4 (`nss_two_body_orbit`), ni détectable en recherche aveugle : sans le transit, le pic à 14,5 jours (Δχ² = 21,6 avec 4 inconnues) n'est qu'à peine au-dessus des autres pics (15,6 ; 15,3). **C'est exactement le gain attendu de la méthode.**
- **TOI-7019 b** (naine brune) : détectée, mais amplitude 2,4 σ au-dessus de l'attendu. Pour cette orbite excentrique, ω est inconnu (absent d'exoplanet.eu) et pris au maximum sur une grille, ce qui biaise l'amplitude vers le haut. À reprendre avec l'ω publié.
- Les cinq autres sont des non-détections compatibles avec l'attendu (écarts de −2,1 à +0,8 σ).

### Contrôle 4 — fausses alarmes

Le même ajustement avec 400 périodes et instants de transit tirés au hasard, sur 12 étoiles (4 800 essais) : Δχ² > 9,21 dans 1,44 % des cas (1,00 % attendu), > 13,8 dans 0,25 % (0,10 % attendu), ≥ 21,9 dans 0,08 %. Les erreurs ont une queue un peu plus lourde que la théorie : **les seuils de détection doivent être calibrés par des essais au hasard, étoile par étoile**, pas tirés de la loi du χ². Une étoile (HAT-P-52, source 128623485853170432) a un périodogramme anormalement élevé, sans période dominante : signe de mesures problématiques plutôt que d'un compagnon.

### Contrôle 5 — forme de l'orbite (excentricité)

Le modèle circulaire sous-estime la masse quand l'orbite est allongée : TOI-2119 b (e = 0,34) sort à 53 MJ en circulaire, 73 MJ (67–79) avec la forme de l'orbite Gaia, pour 64–67 MJ publiés ; Kepler-1514 b (e = 0,40) : 1,2 MJ en circulaire, 5,4 MJ (2,7–8,8) avec l'excentricité publiée, pour 5,3 MJ publiés. Le relevé utilise donc, dans l'ordre : l'orbite Gaia DR4 publiée à la période du transit (e de Gaia ; ω et ω + 180°, car les orbites astrométriques laissent ω indéterminé à 180° près : sur environ 1 000 étoiles ayant aussi une orbite SB1, la moitié des écarts valent 0°, l'autre moitié 180°) ; l'excentricité publiée (exoplanet.eu) ; sinon un mélange de formes pondéré par la loi d'excentricité de Kipping (2013), avec une borne « sûre » (pire excentricité jusqu'à 0,5). Script : `check5_published_masses.py`.

### Contrôle 6 — validation sur de vraies binaires à éclipses

146 binaires à éclipses TESS (Prša et al. 2022) dont l'étoile principale a une orbite spectroscopique Gaia DR4 (SB1) et un compagnon peu lumineux : l'orbite en vitesse, l'instant d'éclipse et la parallaxe prédisent le mouvement que la méthode doit mesurer, de façon indépendante. Script : `check6_eclipsing_sb1.py` ; résultats : `reports/controle6_binaires_sb1.csv`.

- Aucun biais : mesuré / prédit = 1,02 (médiane, forme de l'orbite connue) ; sur les 25 étoiles ayant aussi une orbite astrométrique Gaia, notre ajustement redonne celle de Gaia (0,98).
- Erreurs trop optimistes : la valeur prédite n'est sous notre borne à 95 % que dans 84 % des cas. Avec les erreurs multipliées par 2, 95 %. **Le relevé applique ce facteur** (`orbit.EMPIRICAL_ERROR_SCALE`).
- Convention de ω des orbites SB1 : dans 15 cas tranchés sur 19, celle des vitesses radiales (transit à ν = 90° − ω).
- Erreur corrigée en cours de route : les instants d'éclipse du catalogue Prša sont en BJD − 2 457 000 ; pris pour des BJD, ils avaient fait croire à un biais de −15 %.

### Contrôle 7 — compagnon lumineux (TOI-1635.01)

TOI-1635.01 (statut ExoFOP : faux positif) montrait un mouvement de l'étoile équivalent à 52 MJ. Les courbes TESS (30 secteurs) révèlent une éclipse secondaire de 7,7 % à la phase 0,75, répétée sur 17 orbites : le compagnon brille presque autant que l'étoile, c'est une étoile, et la masse « compagnon sombre » ne vaut pas (une compagne lumineuse réduit le mouvement du photocentre). Le test d'éclipse secondaire du pipeline ne regardait que la phase 0,5 et l'avait laissé passer : il cherche désormais à toutes les phases, avec une significativité tirée de la médiane des orbites ; seuil 20, calibré sur de vraies courbes (0,5 % des planètes confirmées ou connues signalées, 1/183). Le relevé l'applique aux TOI qui montrent un indice de mouvement. Script : `check_toi1635.py`.

### Étude inverse — chercher dans TESS les transits prédits par les orbites Gaia

Idée : partir des candidats astrométriques de Gaia DR4 (Gaia-ASOI, planètes et naines brunes) dont l'orbite est vue presque par la tranche, prédire l'instant du transit et le chercher dans TESS. Scripts : `rev0_validate_eb.py`, `rev1_transit_probability.py`, `rev2_tess_coverage.py`, `rev3_tess_check.py` ; résultats : `reports/inverse_*.csv`.

- **Les inclinaisons et instants Gaia sont fiables** (`rev0`) : sur 227 binaires à éclipses TESS (Prša et al. 2022) ayant une orbite astrométrique DR4 à la même période, inclinaison médiane 89,6° ; (i − 90)/σ a une dispersion de 1,36 (erreurs publiées trop petites d'environ 1,4) ; instant de conjonction prédit à 0,018 période près (médiane), 94 % à moins de 2 σ (en retenant la plus proche des deux orientations de ω).
- **Rendement attendu** (`rev1`, `rev2`) : 6 253 étoiles analysables ; Σ des probabilités de transit 36 (planètes 9,7 ; naines brunes 31,2 ; étoiles 1,9) ; transits tombant dans des secteurs TESS observés : 12,2. Les périodes sont longues (médiane 1 388 j) et l'instant du transit n'est connu qu'à environ un mois près (médiane 34,5 j) : pour les orbites les plus sûres (« Orbital », significativité ≥ 10, P ≥ 60 j), 0,75 transit attendu au total.
- **Vérification directe** (`rev3`) : 26 candidats à courte période (P < 60 j, probabilité de transit ≥ 5 %) vérifiés dans TESS, 5,5 transits attendus (dont 1,0 pour la binaire de contrôle ci-dessous), profondeurs attendues de 0,5 à 40 %, bien au-dessus du bruit. Seul le contrôle positif est retrouvé : Gaia-ASOI-07908, binaire à éclipses (EclipsingSpectroSB2), éclipse de 16 % exactement à la phase prédite. Aucun transit de planète ou de naine brune. Deux creux (Gaia-ASOI-00902, Gaia-ASOI-07060) ne tombent pas à la phase prédite et ne sont pas des transits réguliers. Gaia-ASOI-07926 (compagnon de 574 MJ, i = 88,2 ± 0,9°, P = 16,4 j) devrait éclipser profondément et ne montre rien dans TESS : contradiction non résolue (identification TIC à vérifier).
- **Conclusion** : les inclinaisons Gaia ne sont pas en cause ; la plupart des orbites astrométriques à courte période de la liste Gaia-ASOI (surtout des solutions « OrbitalAlternative » peu significatives) ne correspondent pas à des compagnons réels vus par la tranche. La recherche inverse n'est pas rentable avec DR4. Résultat négatif utile : prudence sur ces candidats à courte période.

## Sensibilité

Pour une étoile G ≈ 12–13, l'erreur sur l'amplitude vaut ≈ 0,009 mas ; une détection fiable demande ≈ 0,04 mas. Pour une étoile de type solaire à 100 pc, cela correspond à environ 35 MJ à 15 jours, 10 MJ à 100 jours, 4 MJ à un an (moitié à 50 pc). La méthode mesure donc **les naines brunes et les super-Jupiters à longue période** ; elle ne mesure pas la masse des Jupiters chauds.

## Conclusion

La méthode fonctionne sur de vraies données : modèle de mesure et d'orbite validés, une naine brune connue retrouvée avec la bonne masse alors que Gaia seul ne la détectait pas, fausses alarmes mesurées. Les produits scientifiques réalistes sont :

1. **Repérer, parmi les candidats TESS (TOI) sans mesure de masse, ceux dont le compagnon est une naine brune ou une étoile**, et en donner la masse : les naines brunes en transit dont la masse est mesurée sont rares, et c'est un résultat nouveau.
2. **Des masses limites** (exclusion d'un compagnon stellaire) pour les TOI à période longue, utiles à leur validation statistique.

Prochaine étape proposée : appliquer la méthode aux TOI d'ExoFOP où une naine brune serait détectable (période ≥ 5 jours, étoile assez proche), avec des seuils calibrés étoile par étoile par des essais au hasard.

## Limites et points ouverts

- Les hôtes très brillants (G ≲ 9) n'ont parfois pas de parallaxe DR4 : méthode inapplicable.
- L'excentricité et ω doivent venir des vitesses radiales ; sinon, on balaie ω et l'amplitude est biaisée vers le haut (cas TOI-7019).
- Le modèle suppose un compagnon sombre ; une compagne lumineuse réduit le mouvement du photocentre (la masse serait alors sous-estimée). Elle est cherchée par l'éclipse secondaire (contrôle 7) ; une compagne lumineuse dont l'éclipse secondaire n'a pas lieu (orbite excentrique et inclinée) échapperait à ce test.
- 10 objets de contrôle seulement : la validation reste mince. Les naines brunes en transit connues plus lointaines (signal < 0,010 mas) n'ont pas été testées.
