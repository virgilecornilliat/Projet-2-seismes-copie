Ce repo contient les données du mini-projet MIG séismi no 2

Convention de nomage des dataframes:
    une lettre pour le type des données qu'il contient:
        Q pour Quakes, contient des données sismiques
        W pour Wells, contient des informations sur les puits dde forage
        H pour Hydraulic, contient des données sur l'injecton de fluides dans la milieu
    deux lettre au format Mm pour le nom du lieu, les deux premières
        Ve pour Vendenheim
        So pour Soultz sous forêt
    une date éventuelle, labsence de date equivaut à une période contenant toutes les autres
    exemple:
        QSo2005 pour les séismes à Soultz-sous-forêt en 2005.


Organisation de documents
    contient des documents utiles de documentation

Organisation du fichier data:
    data contient les dossiers regroupant par site d'extraction les fichiers csv de données sismiques et hydrauliques
    exeption: soultz_sous_forêt contient des documents sur les données hydrauliques

Colonnes des csv :
    - Date : date et heure
    - Day : jour
    - Time : heure
    - Time_r : temps relatif
    - Lat : latitude (en degrés)
    - Long : longitude (en degrés)
    - X : 
    - Y :
    - Z : 
    - Elevation : 
    - Depth : profondeur 

    fichiers Q :
    - Mw : magnitude
    - Ml : magnitude locale

    fichiers H :
    - Inj_volume : volume injecté (m3)
    - C_inj_volume : volume injecté cumulé (m3)
    - C_out_volume : volume cumulé en sortie (m3)
    - Inj_rate : débit injecté (m3/h)
    - Prod_rate : débit produit 
    - tank_pressure : pression dans le tank (bar)
    - wellhead_pressure : pression en tête de puit (bar)
    - annulus_pressure : pression dans l'annulus (bar)
    - Temp_fluid : température du fluide (degres)
    - Density : densité du fluide (g/cm3)
    - wl : niveau de l'eau (water level) (m)

    fichiers Soult: (bar)
    Quand il y a une valeur avec un n° après cela correspond 
    à GPK 1,2,...
    Pw3 - GPK3 wellhead pressure
    Pan3 - GPK3 annulus pressure
    Pw2 - GPK2 wellhead pressure
    Pan2 - GPK2 annulus pressure
    Pw4 - GPK4 wellhead pressure
    Pan4 - GPK4 annulus pressure
    Pan_EPS1 - EPS1 annulus pressure
    et aussi pour GPK1 etc. 

    fichiers W : 
    - Name : nom du puit 
    - Year : année
    - Temp : température
    - ..._end : date de fin/année de fin
    - Type

    rate_r -> 1/s
    valeur_unite -> nouvelle unite

    Bedretto phases :
	- VALTER1 : 11/2021 à 03/2022 : date=1
	- VALTER2 : 06/2022 à 07/2023 : date=2
	- MzeroA : 04/2024 : date=3
	- MzeroB : après 07/2024 : date=4