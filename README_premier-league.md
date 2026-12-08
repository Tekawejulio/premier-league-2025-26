# Analyse de la Premier League 2025-26

Analyse exploratoire en Python des 380 matchs de la saison 2025-26 de Premier League : avantage du domicile, buts, tirs, classement, mi-temps et discipline.

## Objectifs

- Charger, vérifier et préparer les résultats d'une saison complète.
- Répondre à six questions sur le jeu, avec des chiffres et des graphiques.
- Reconstruire le classement à partir des seuls résultats des matchs et le comparer au classement officiel.

## Données

Source : fichier `E0.csv` du site [football-data.co.uk](https://www.football-data.co.uk) (Premier League, saison 2025-26).

Le fichier contient 380 matchs et 132 colonnes. Seules les 22 colonnes décrivant les matchs ont été gardées (les autres sont des cotes de paris), et elles ont été renommées :

| Colonne | Description |
|---|---|
| `Date` | Date du match (convertie en date) |
| `equipe_dom`, `equipe_ext` | Équipe à domicile, équipe à l'extérieur |
| `buts_dom`, `buts_ext` | Buts à la fin du match |
| `resultat` | Résultat final : H (domicile), D (nul), A (extérieur) |
| `buts_mt_dom`, `buts_mt_ext`, `resultat_mt` | Les mêmes informations à la mi-temps |
| `arbitre` | Arbitre du match |
| `tirs_dom`, `tirs_ext` | Tirs |
| `cadres_dom`, `cadres_ext` | Tirs cadrés |
| `fautes_dom`, `fautes_ext` | Fautes |
| `corners_dom`, `corners_ext` | Corners |
| `jaunes_dom`, `jaunes_ext`, `rouges_dom`, `rouges_ext` | Cartons |

## Vérifications de qualité

- Aucune valeur manquante dans les colonnes utilisées.
- Aucun doublon.
- Chacune des 20 équipes joue exactement 19 matchs à domicile.
- Le résultat (`H`, `D`, `A`) est cohérent avec les buts dans les 380 matchs.

Aucune correction n'a été nécessaire.

## Résultats

### 1. L'avantage du domicile

| Résultat | Matchs | Part |
|---|---|---|
| Victoire à domicile | 162 | 42,6 % |
| Nul | 104 | 27,4 % |
| Victoire à l'extérieur | 114 | 30,0 % |

Les équipes gagnent 12,6 points de pourcentage de plus à domicile qu'à l'extérieur.

![Résultats des matchs](images/resultats.png)

### 2. Les buts

Il y a 2,75 buts par match en moyenne, dont 1,53 pour l'équipe à domicile et 1,22 pour l'équipe à l'extérieur. Le total le plus fréquent est de 3 buts (101 matchs). 27 matchs se sont terminés 0-0, et le match le plus prolifique est Fulham 4-5 Man City (9 buts, 2 décembre 2025).

![Buts par match](images/buts_par_match.png)

### 3. Tirs et résultat

Le nombre total de tirs prédit mal le résultat, alors que les tirs cadrés distinguent bien mieux les vainqueurs.

| Situation | Matchs | Victoire dom. | Nul | Victoire ext. |
|---|---|---|---|---|
| Domicile avec plus de tirs | 238 | 47,1 % | 26,1 % | 26,9 % |
| Extérieur avec plus de tirs | 122 | 35,2 % | 30,3 % | 34,4 % |
| Domicile avec plus de tirs cadrés | 198 | 61,6 % | 23,2 % | 15,2 % |
| Extérieur avec plus de tirs cadrés | 139 | 18,7 % | 30,2 % | 51,1 % |

![Écart de tirs selon le résultat](images/ecart_tirs_resultat.png)

### 4. Le classement reconstruit

Les points (3 pour une victoire, 1 pour un nul) ont été recalculés à partir des 380 résultats, avec la différence de buts puis les buts marqués pour départager. Le total fait 1 036 points, et les quatre premières équipes ont exactement les mêmes chiffres que dans le classement officiel : Arsenal (85 points), Man City (78), Man United (71) et Aston Villa (65).

![Classement reconstruit](images/classement.png)

### 5. Mi-temps et fin de match

- 145 matchs sur 380 (38,2 %) changent d'issue entre la mi-temps et la fin.
- 593 buts sur 1 045 (57 %) sont marqués en seconde période.
- Mener à la mi-temps débouche sur une victoire dans 74,5 % des cas à domicile et 70,3 % à l'extérieur.
- Sur les 23 retournements complets, 12 concernent une équipe à domicile qui menait et a perdu, et 11 une équipe à l'extérieur qui menait et a perdu.

![Mi-temps et résultat final](images/mi_temps_fin_match.png)

### 6. La discipline

- Les équipes à l'extérieur reçoivent environ 25 % de cartons jaunes de plus que celles à domicile (2,08 contre 1,67 par match), pour un nombre de fautes comparable (10,99 contre 10,65).
- Tottenham est l'équipe qui prend le plus de jaunes (101), Arsenal celle qui en prend le moins (51).
- Les cinq premières du classement sont toutes dans la moitié basse pour les cartons jaunes.
- Les cartons rouges sont rares (39 sur la saison), trop peu pour conclure.

![Cartons jaunes par équipe](images/cartons_par_equipe.png)

## Limites

- Une seule saison : les écarts observés (avantage du domicile, mener à la mi-temps, cartons) ne prouvent pas une tendance stable.
- L'analyse est descriptive : elle montre des liens, pas des causes.
- Les moyennes par arbitre reposent sur peu de matchs et n'ont pas été interprétées.

## Technologies

- Python 3.13
- pandas
- matplotlib
- seaborn

## Lancer le projet

```bash
git clone https://github.com/Tekawejulio/premier-league-2025-26.git
cd premier-league-2025-26
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python analyse.py
```

## Structure du dépôt

```
premier-league-2025-26/
├── data/
│   └── E0.csv
├── images/
├── analyse.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Auteur

Julio Nephyl Tekawe Chendjou - [GitHub](https://github.com/Tekawejulio) · [LinkedIn](https://www.linkedin.com/in/tekawe-chendjou-julio-nephyl-165652330)
