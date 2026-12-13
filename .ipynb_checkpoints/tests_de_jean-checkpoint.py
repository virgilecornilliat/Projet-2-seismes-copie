import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from donnees import data

data('Soultz-sous-foret',2004).H.head(2)

data('Soultz-sous-foret',2004).Q.head(2)

data('Soultz-sous-foret',2004).hydrogeologic('1D',aggQ='max',colQ='Mw',aggH='max',colH='Pw4',unitH='bar',minH=None, maxH=None,top=False,affiche=True,save=False)

data("Simulation").Q['Position'].str[12:20]

data("Simulation1").Q


