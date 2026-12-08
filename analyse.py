import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_columns", None)

colonnes = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR",
            "HTHG", "HTAG", "HTR", "Referee", "HS", "AS", "HST", "AST",
            "HF", "AF", "HC", "AC", "HY", "AY", "HR", "AR"]

df = pd.read_csv("data/E0.csv", usecols=colonnes)
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

df = df.rename(columns={
    "HomeTeam": "equipe_dom",
    "AwayTeam": "equipe_ext",
    "FTHG": "buts_dom",
    "FTAG": "buts_ext",
    "FTR": "resultat",
    "HTHG": "buts_mt_dom",
    "HTAG": "buts_mt_ext",
    "HTR": "resultat_mt",
    "Referee": "arbitre",
    "HS": "tirs_dom",
    "AS": "tirs_ext",
    "HST": "cadres_dom",
    "AST": "cadres_ext",
    "HF": "fautes_dom",
    "AF": "fautes_ext",
    "HC": "corners_dom",
    "AC": "corners_ext",
    "HY": "jaunes_dom",
    "AY": "jaunes_ext",
    "HR": "rouges_dom",
    "AR": "rouges_ext",
})

print(df.columns)

#print(df.shape)
#print(df.info())
#print(df.head())
print(df.columns)

print("Doublons :", df.duplicated().sum())
print(df["equipe_dom"].value_counts())
print(len(df[(df["buts_dom"] > df["buts_ext"]) & (df["resultat"] != "H")]))
print(len(df[(df["buts_dom"] == df["buts_ext"]) & (df["resultat"] != "D")]))
print(len(df[(df["buts_dom"] < df["buts_ext"]) & (df["resultat"] != "A")]))

print(df["resultat"].value_counts())
print(df["resultat"].value_counts(normalize=True) * 100)

sns.countplot(data=df, x="resultat", order=["H", "D", "A"])
plt.title("Résultats des matchs de Premier League 2025-26")
plt.xlabel("Résultat (H = domicile, D = nul, A = extérieur)")
plt.ylabel("Nombre de matchs")
plt.savefig("images/resultats.png", dpi=150, bbox_inches="tight")
plt.show()

df["buts_total"] = df["buts_dom"] + df["buts_ext"]

print("Buts par match :", df["buts_total"].mean())
print("Buts à domicile :", df["buts_dom"].mean())
print("Buts à l'extérieur :", df["buts_ext"].mean())

sns.countplot(data=df, x="buts_total")
plt.title("Nombre de buts par match, Premier League 2025-26")
plt.xlabel("Buts dans le match")
plt.ylabel("Nombre de matchs")
plt.savefig("images/buts_par_match.png", dpi=150, bbox_inches="tight")
plt.show()

colonnes_affichees = ["Date", "equipe_dom", "equipe_ext", "buts_dom", "buts_ext", "buts_total"]
print(df[colonnes_affichees].sort_values("buts_total", ascending=False).head())

df["diff_tirs"] = df["tirs_dom"] - df["tirs_ext"]

print(df.groupby("resultat")[["tirs_dom", "tirs_ext", "cadres_dom", "cadres_ext"]].mean())

sns.boxplot(data=df, x="resultat", y="diff_tirs", order=["H", "D", "A"])
plt.title("Écart de tirs (domicile - extérieur) selon le résultat")
plt.xlabel("Résultat (H = domicile, D = nul, A = extérieur)")
plt.ylabel("Tirs à domicile moins tirs à l'extérieur")
plt.savefig("images/ecart_tirs_resultat.png", dpi=150, bbox_inches="tight")
plt.show()


plus_de_tirs_dom = df[df["tirs_dom"] > df["tirs_ext"]]
print(len(plus_de_tirs_dom))
print(plus_de_tirs_dom["resultat"].value_counts(normalize=True) * 100)

plus_de_tirs_ext = df[df["tirs_ext"] > df["tirs_dom"]]
print(len(plus_de_tirs_ext))
print(plus_de_tirs_ext["resultat"].value_counts(normalize=True) * 100)

plus_de_cadres_dom = df[df["cadres_dom"] > df["cadres_ext"]]
print(len(plus_de_cadres_dom))
print(plus_de_cadres_dom["resultat"].value_counts(normalize=True) * 100)

plus_de_cadres_ext = df[df["cadres_ext"] > df["cadres_dom"]]
print(len(plus_de_cadres_ext))
print(plus_de_cadres_ext["resultat"].value_counts(normalize=True) * 100)


df["pts_dom"] = df["resultat"].map({"H": 3, "D": 1, "A": 0})
df["pts_ext"] = df["resultat"].map({"H": 0, "D": 1, "A": 3})

points = (df.groupby("equipe_dom")["pts_dom"].sum()
          + df.groupby("equipe_ext")["pts_ext"].sum())

buts_pour = (df.groupby("equipe_dom")["buts_dom"].sum()
             + df.groupby("equipe_ext")["buts_ext"].sum())
buts_contre = (df.groupby("equipe_dom")["buts_ext"].sum()
               + df.groupby("equipe_ext")["buts_dom"].sum())

victoires = (df[df["resultat"] == "H"].groupby("equipe_dom").size()
             .add(df[df["resultat"] == "A"].groupby("equipe_ext").size(), fill_value=0))
nuls = (df[df["resultat"] == "D"].groupby("equipe_dom").size()
        .add(df[df["resultat"] == "D"].groupby("equipe_ext").size(), fill_value=0))
defaites = (df[df["resultat"] == "A"].groupby("equipe_dom").size()
            .add(df[df["resultat"] == "H"].groupby("equipe_ext").size(), fill_value=0))

classement = pd.DataFrame({
    "V": victoires,
    "N": nuls,
    "D": defaites,
    "buts_pour": buts_pour,
    "buts_contre": buts_contre,
    "points": points,
}).astype(int)

classement["diff"] = classement["buts_pour"] - classement["buts_contre"]
classement = classement.sort_values(["points", "diff", "buts_pour"], ascending=False)
classement = classement.reset_index(names="equipe")
classement.index = classement.index + 1

print(classement)
print("Total des points :", classement["points"].sum())

plt.figure(figsize=(8, 7))
sns.barplot(data=classement, x="points", y="equipe")
plt.title("Classement reconstruit, Premier League 2025-26")
plt.xlabel("Points")
plt.ylabel("Équipe")
plt.savefig("images/classement.png", dpi=150, bbox_inches="tight")
plt.show()
tableau = pd.crosstab(df["resultat_mt"], df["resultat"])
print(tableau)
print(pd.crosstab(df["resultat_mt"], df["resultat"], normalize="index") * 100)

sns.heatmap(tableau, annot=True, fmt="d", cmap="Blues")
plt.title("Résultat à la mi-temps et résultat final")
plt.xlabel("Résultat final")
plt.ylabel("Résultat à la mi-temps")
plt.savefig("images/mi_temps_fin_match.png", dpi=150, bbox_inches="tight")
plt.show()

df["change"] = df["resultat_mt"] != df["resultat"]
print(df["change"].sum())
print(df["change"].mean() * 100)
buts_1re = (df["buts_mt_dom"] + df["buts_mt_ext"]).sum()
buts_total = (df["buts_dom"] + df["buts_ext"]).sum()
buts_2e = buts_total - buts_1re
print("1re période :", buts_1re, " 2e période :", buts_2e)

retournements = df[((df["resultat_mt"] == "H") & (df["resultat"] == "A"))
                   | ((df["resultat_mt"] == "A") & (df["resultat"] == "H"))]
print(len(retournements))
print(retournements[["Date", "equipe_dom", "equipe_ext",
                     "buts_mt_dom", "buts_mt_ext", "buts_dom", "buts_ext"]])

menait_dom = df[df["resultat_mt"] == "H"]
print(len(menait_dom))
print(menait_dom["resultat"].value_counts())
print(menait_dom["resultat"].value_counts(normalize=True) * 100)

menait_ext = df[df["resultat_mt"] == "A"]
print(len(menait_ext))
print(menait_ext["resultat"].value_counts())
print(menait_ext["resultat"].value_counts(normalize=True) * 100)

jaunes = (df.groupby("equipe_dom")["jaunes_dom"].sum()
          + df.groupby("equipe_ext")["jaunes_ext"].sum())
rouges = (df.groupby("equipe_dom")["rouges_dom"].sum()
          + df.groupby("equipe_ext")["rouges_ext"].sum())
fautes = (df.groupby("equipe_dom")["fautes_dom"].sum()
          + df.groupby("equipe_ext")["fautes_ext"].sum())

discipline = pd.DataFrame({"jaunes": jaunes, "rouges": rouges, "fautes": fautes})
discipline = discipline.sort_values("jaunes", ascending=False)
discipline = discipline.reset_index(names="equipe")
print(discipline)
print(discipline[["jaunes", "rouges", "fautes"]].sum())

plt.figure(figsize=(8, 7))
sns.barplot(data=discipline, x="jaunes", y="equipe")
plt.title("Cartons jaunes par équipe, Premier League 2025-26")
plt.xlabel("Cartons jaunes")
plt.ylabel("Équipe")
plt.savefig("images/cartons_par_equipe.png", dpi=150, bbox_inches="tight")
plt.show()

df["jaunes_total"] = df["jaunes_dom"] + df["jaunes_ext"]
df["fautes_total"] = df["fautes_dom"] + df["fautes_ext"]

arbitres = df.groupby("arbitre").agg(
    matchs=("arbitre", "size"),
    jaunes_par_match=("jaunes_total", "mean"),
    fautes_par_match=("fautes_total", "mean"),
)
arbitres = arbitres[arbitres["matchs"] >= 10].sort_values("jaunes_par_match", ascending=False)
print(arbitres)

print("Jaunes à domicile par match :", df["jaunes_dom"].mean())
print("Jaunes à l'extérieur par match :", df["jaunes_ext"].mean())
print("Rouges à domicile :", df["rouges_dom"].sum())
print("Rouges à l'extérieur :", df["rouges_ext"].sum())
print("Fautes à domicile par match :", df["fautes_dom"].mean())
print("Fautes à l'extérieur par match :", df["fautes_ext"].mean())