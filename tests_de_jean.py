import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from donnees import data

data('Soultz-sous-foret',1993).H

data('Cooper_bassin',2003).Q

data('Cooper_bassin',2012).hydrogeologic('1D',aggQ='max',colQ='Ml',aggH='max',colH='Wellhead_pressure',unitH='bar',minH=400, maxH=600,affiche=True,save=True)


