import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_columns", None)

colonnes = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR",
            "HTHG", "HTAG", "HTR", "Referee", "HS", "AS", "HST", "AST",
            "HF", "AF", "HC", "AC", "HY", "AY", "HR", "AR"]

df = pd.read_csv("data/E0.csv", usecols=colonnes)
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

print(df.shape)
print(df.info())
print(df.head())