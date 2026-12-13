import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from donnees import data

df = pd.read_csv("liste_des_lieux.csv")
df["Date"] = df["Date"].astype(int)
df["b"] = df["Date"].astype(float)
for i in range (len(df)) :
    df.loc[i,"b"] =  data(df.loc[i,"Lieu"],df.loc[i,"Date"]).distribution_mag(False)[0]
df.to_csv("liste_lieux_avec_b.csv")