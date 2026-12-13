# %matplotlib widget
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

class data:
    def __init__(self,loc,date=-1):
        self.loc=loc
        self.date=date
        if loc=="Rittershoffen": #fini
            self.W = (pd.read_csv("data/rittershoffen/rittershoffen_puits.csv", sep=','))
            self.Q = (pd.read_csv("data/rittershoffen/Rittershoffen_seismes.txt", sep='|')).drop(columns=["# EventID","Author","Catalog","Contributor","ContributorID","MagnitudeAuthor","EventLocationName","EventType"])
            self.Q['Date']=pd.to_datetime(self.Q['Date'])
            self.Q['Depth_km'] = 1000 * self.Q['Depth_km']
            self.Q.rename(columns={'Depth_km':'Depth'}, inplace = True)
        elif loc=="Vendenheim": #fini
            self.Q = (pd.read_csv("data/vendenheim/Vendenheim_2018-2022_seismes.csv", sep=';')).drop(columns=["Relocated","Cluster_id"])
            self.Q['Lat'] = self.Q['Lat'].str.replace(',','.').astype(float)
            self.Q['Long'] = self.Q['Long'].str.replace(',','.').astype(float)
            self.Q['Date'] = pd.to_datetime(self.Q['Date'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S,%f')
            self.Q.drop(columns=['Time'],inplace=True)
            self.Q['Mw'] = self.Q['Mw'].str.replace(',','.').astype(float)
            self.W = (pd.read_csv("data/vendenheim/Vendenheim_puits_localisation.csv", sep=',')) 
            if date == 2020 :
                self.H = (pd.read_csv("data/vendenheim/Vendenheim_2020_hydraulique_GT1_GT2.csv", sep=';'))
                self.H['Date'] = pd.to_datetime(self.H['Date'] + " " + self.H['Time'], format='%d/%m/%Y %H:%M:%S')
                self.H.drop(columns=['Time'],inplace=True)
            elif date == 2019 or date == -1 :
                inj=pd.read_csv("data/vendenheim/Vendenheim_2019_hydraulique_GT2_injection.csv", sep=';')
                inj['type'] = "inj"
                ext=pd.read_csv("data/vendenheim/Vendenheim_2019_hydraulique_GT1_extraction.csv", sep=';')
                ext['type'] = "ext"
                self.H=pd.concat([inj,ext])
                self.H['Date'] = pd.to_datetime(self.H['Date'] + " " + self.H['Time'], format='%d/%m/%Y %H:%M:%S')
                self.H.drop(columns=['Time'],inplace=True)
        elif loc=="Gross-schoenebeck": #fini
            self.Q = (pd.read_csv("data/gross_schoenebeck/gross_schoenebeck_seismes.txt", sep=',')).drop(columns=['ID','E','R','sigma_a','delta_sigma'])
            self.Q['Depth']=1000*self.Q['Depth']
            self.Q['Date'] = pd.to_datetime(self.Q['Date'])
            self.H = (pd.read_csv("data/gross_schoenebeck/gross_schoenebeck_injections.txt", sep=','))
            self.H['Date'] = pd.to_datetime(self.H['Date'])
        elif loc=="Soultz-sous-foret":
            self.W=pd.read_csv("data/soultz_sous_foret/well.txt",sep=';')
            if date == 1993:
                self.Q = pd.read_csv("data/soultz_sous_foret/1993-Catalogue.csv",sep=';',skiprows=34).drop(columns=['ID','E.No.','East (m)','North (m)','Ap','As','R','Sd','Date (local)','Time (local)','Unnamed: 18','Test'])
                self.H = pd.concat([pd.read_csv("data/soultz_sous_foret/1993-Hydraulics_september.csv",sep=';'),pd.read_csv("data/soultz_sous_foret/1993-Hydraulics_october_2.csv",sep=";")])
                self.Q['Date']=pd.to_datetime(self.Q['Day'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S.%f')
                self.H['Date']=pd.to_datetime(self.H['Date'])
                self.H[['q_in_csma (l/s)','q_ex_csma (l/s)','q_in_comb_max (l/s)','q_ex_comb_max (l/s)','q_well_pos (l/s)']]=self.H[['q_in_csma (l/s)','q_ex_csma (l/s)','q_in_comb_max (l/s)','q_ex_comb_max (l/s)','q_well_pos (l/s)']]*3.6
                self.H.rename({'q_in_csma (l/s)':'q_in_csma (m3/h)','q_ex_csma (l/s)':'q_ex_csma (m3/h)','q_in_comb_max (l/s)':'q_in_comb_max (m3/h)','q_ex_comb_max (l/s)':'q_ex_comb_max (m3/h)','q_well_pos (l/s)':'q_well_pos (m3/h)','Mm':'Mw'},axis=1,inplace=True)
                self.Q.drop(columns=['Day','Time'],inplace=True)
            elif date == 2000:
                self.Q = pd.read_csv("data/soultz_sous_foret/2000-Catalogue.csv",sep=';',skiprows=16).drop(columns=['E. ID','RMS'])
                self.Q['Date']=pd.to_datetime(self.Q['Day'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S.%f')
                self.Q.drop(columns=['Day','Time'],inplace=True)
                self.H = pd.concat([pd.read_csv("data/soultz_sous_foret/2000_30juin-13juil_hydraulics.csv",sep=';',skiprows=1),pd.read_csv("data/soultz_sous_foret/2000_13juil-20juil_hydraulics.csv",sep=";")]).drop(columns=['date_time_local','blabla','Date_l','bla'])
                self.H['Date']=pd.to_datetime(self.H['Date'])
                self.H[['qin4 (l/s)','qin_total (l/s)']]=self.H[['qin4 (l/s)','qin_total (l/s)']]*3.6
                self.H.rename({'qin_total (l/s)':'Inj_rate (m3/h)','qin4 (l/s)':'Inj_rate4 (m3/h)'},axis=1,inplace=True)
                self.H['Pw1'] = pd.to_numeric(self.H['Pw1'], errors='coerce')
            elif date == 2003:
                self.Q = pd.read_csv("data/soultz_sous_foret/2003-Catalogue.csv",sep=';',skiprows=16)
                self.Q['Day'] = pd.to_datetime(self.Q['Day'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S')
                self.Q = self.Q.drop(columns=['Time', 'Moment (N.m)'])
                self.Q.rename(columns={'Day': 'Date'}, inplace=True)
                self.H = pd.concat([pd.read_csv("data/soultz_sous_foret/2003-Hydraulic2.csv",sep=';'),pd.read_csv("data/soultz_sous_foret/2003-Hydraulic1.csv",sep=";")])
                self.H = self.H.drop(columns=['Tw2_GPK2', 'Pw2_GPK3', 'Pw2_GPK2','Date and time (UTC+1)'])
                self.H['Date'] = pd.to_datetime(self.H['Date'], format='%d/%m/%Y %H:%M:%S')
            elif date == 2004:
                self.Q = pd.read_csv("data/soultz_sous_foret/2004-Catalogue.csv",sep=';',skiprows=16)
                self.H = pd.concat([pd.read_csv("data/soultz_sous_foret/2004_07sept-12sept_hydraulics.csv",sep=';',skiprows=21),pd.read_csv("data/soultz_sous_foret/2004_12sept-02oct_hydraulics.csv",sep=";",skiprows=27)])
                self.Q['Day']= pd.to_datetime(self.Q['Day'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S')
                self.Q.rename(columns={'Day':'Date'}, inplace = True)
                self.Q.drop(columns=['Time','Moment (N.m)'], inplace = True)
                self.H['Date']=pd.to_datetime(self.H['Date'], format='%d/%m/%Y %H:%M:%S')
                self.H['Inj_rate_4_l.s-1'] = 3.6 * self.H['Inj_rate_4_l.s-1']
                self.H.rename(columns = {'Inj_rate_4_l.s-1':'Inj_rate_4'}, inplace = True)
                self.H['Prod_rate3_l.s-1'] = 3.6 * self.H['Prod_rate3_l.s-1']
                self.H.rename(columns = {'Prod_rate3_l.s-1':'Prod_rate_3'}, inplace = True)
            elif date == 2005 or date==-1:
                self.date = 2005
                self.Q = pd.read_csv("data/soultz_sous_foret/2005-Catalogue.csv",sep=';',skiprows=16)
                self.Q['Day'] = pd.to_datetime(self.Q['Day'] + " " + self.Q['Time'], format='%d/%m/%Y %H:%M:%S')
                self.Q = self.Q.drop(columns=['Time', 'Moment (N.m)'])
                self.Q.rename(columns={'Day': 'Date'}, inplace=True)
                self.H = pd.read_csv("data/soultz_sous_foret/2005-Hydraulics.csv",sep=';',skiprows=28)
                self.H.drop(columns=['Experiment test'],inplace = True)
                self.H['Date']=pd.to_datetime(self.H['Date'], format='%d/%m/%Y %H:%M:%S')
        elif loc=="Californie":
            self.W =  pd.read_csv("data/californie_thegeysers/californie_injectionwells.csv")
            if date == 1969 or date == -1:
                self.date = '1969-2012'
                self.Q = pd.concat([pd.read_csv("data/californie_thegeysers/californie_1969oct02-2002dec31_catalog.csv"),pd.read_csv("data/californie_thegeysers/californie_2003jan01-2011oct31_catalog.csv")])
                self.H = pd.read_csv("data/californie_thegeysers/californie_1969jan31-2012mai31_monthlyinjection.csv")
                self.H['Inj_volume']*=1000
                self.Q['Date']=pd.to_datetime(self.Q['Date'])
                self.Q['Depth_km'] = 1000 * self.Q['Depth_km']
                self.Q.rename(columns={'Depth_km':'Depth'}, inplace =True)
                self.Q.drop(columns=['ID','MA','MD','MH','MDL','MX','StrikeA','DipA','RakeA'], inplace=True)
                self.H['Date']=pd.to_datetime(self.H['Date'])
            elif date == 2007:
                self.Q = pd.read_csv("data/californie_thegeysers/californie_2007dec10-2014aug23_NQ_catalog.csv")
                self.H = pd.read_csv("data/californie_thegeysers/californie_2007nov19-2015juin17_prati9_injectiondaily.csv")
                self.Q['Date']=pd.to_datetime(self.Q['Date'])
                self.Q['Elevation_km'] = 1000 * self.Q['Elevation_km']
                self.Q.rename(columns={'ELevation_km':'Elevation'}, inplace =True)
                self.Q.drop(columns=['ID','StrikeA','DipA','RakeA'], inplace=True)
                self.H['Date']=pd.to_datetime(self.H['Date'])
                self.H['Inj_rate'] *= 3.6
                self.H['Inj_volume'] = self.integrate()
            self.H['C_inj_volume'] = self.H['Inj_volume'].cumsum()
        elif loc == "Cooper_bassin":
            self.W = pd.read_csv("data/Cooper_bassin/position_puits.csv")
            if date == 2003  or date == -1: #fini
                self.date = 2003
                self.Q = pd.read_csv("data/Cooper_bassin/6.11.2003/Cooper_Basin_Catalog_HAB_1_2003_Reprocessed.csv")
                self.Q = self.Q.drop(columns=['ID','X-relErr', 'Y-relErr', 'Z-relErr'])
                self.Q['Elevation_km'] = 1000 * self.Q['Elevation_km']
                self.Q.rename(columns={'Elevation_km': 'Elevation'}, inplace=True)
                self.Q['Date']=pd.to_datetime(self.Q['Date'])
                self.H = pd.read_csv("data/Cooper_bassin/6.11.2003/Cooper_Basin_HAB_1_2003_Injection_Rate.csv").merge(pd.read_csv("data/Cooper_bassin/6.11.2003/Cooper_Basin_HAB_1_2003_Wellhead_Pressure.csv"))
                self.H['Date']=pd.to_datetime(self.H['Date'])
            elif date == 2005 : #fini
                self.Q = pd.read_csv("data/Cooper_bassin/10.09.2005/Cooper_Basin_Catalog_HAB_1_2005.csv")
                self.Q = self.Q.drop(columns=['ID','X-relErr', 'Y-relErr', 'Z-relErr'])
                self.Q['Elevation_km'] = 1000 * self.Q['Elevation_km']
                self.Q.rename(columns={'Elevation_km': 'Elevation'}, inplace=True)
                self.Q['Date']=pd.to_datetime(self.Q['Date'])
                self.H = pd.read_csv("data/Cooper_bassin/10.09.2005/Cooper_Basin_HAB_1_2005_Injection_Rate.csv").merge(pd.read_csv("data/Cooper_bassin/10.09.2005/Cooper_Basin_HAB_1_2005_Wellhead_Pressure.csv"))
                self.H['Date']=pd.to_datetime(self.H['Date'])
            elif date == 2012 : #fini
                self.Q = pd.read_csv("data/Cooper_bassin/13.11.2012/Cooper_Basin_Catalog_HAB_4.csv")
                self.Q = self.Q.drop(columns=['ID','X-relErr', 'Y-relErr', 'Z-relErr', 'M0', 'StrikeA', 'DipA', 'RakeA'])
                self.Q['Elevation_km'] = 1000 * self.Q['Elevation_km']
                self.Q.rename(columns={'Elevation_km': 'Elevation'}, inplace=True)
                self.Q['Date']=pd.to_datetime(self.Q['Date'])
                self.H = pd.read_csv("data/Cooper_bassin/13.11.2012/Cooper_Basin_HAB_4_Injection_Rate.csv").merge(pd.read_csv("data/Cooper_bassin/13.11.2012/Cooper_Basin_HAB_4_Wellhead_Pressure.csv"))
                self.H['Date']=pd.to_datetime(self.H['Date'])
            self.H['Inj_rate']*=60
            self.H['Wellhead_pressure']*=10
            self.H['Inj_volume'] = self.integrate()
            self.H['C_inj_volume'] = self.H['Inj_volume'].cumsum()
        elif loc == "St-Gallen": #fini
            self.Q = pd.read_csv("data/St-Gallen/ST_GALLEN_Catalog.csv").drop(columns=["ID", "X-relErr", "Y-relErr", "Z-relErr", "NCCP", "NCCS", "NCTS", "RMSCC", "RMSCT", "CID", "NCTP"])
            self.W = pd.read_csv("data/St-Gallen/ST_GALLEN_well_position.csv")
            self.Q['Date']=pd.to_datetime(self.Q['Date'])
            self.Q['Depth_km']=1000*self.Q['Depth_km']
            self.Q.rename(columns={'Depth_km': 'Depth'}, inplace=True)
        elif loc == "Simulation1":
            self.Q = pd.read_excel("data/Sismicité_simulation.xlsx")
            debut = pd.Timestamp("2000-01-01")        # date d'origine, à choisir (arbitraire)

            annees = self.Q["Date"].astype(float)
            self.Q["Date"] = debut + pd.to_timedelta(annees * 365.25, unit="D")
            
            self.Q['X'] = self.Q['Position'].str.strip("()").str.split(",").str[0].str.strip('np.float64()')
            self.Q['Y'] = self.Q['Position'].str.strip("()").str.split(",").str[1].str.strip(' np.float64()')
            self.Q['Z'] = self.Q['Position'].str.strip("()").str.split(",").str[2].str.strip(' np.float64(')
            for c in ["X", "Y", "Z"]:
                self.Q[c] = pd.to_numeric(self.Q[c], errors="coerce")
            self.Q.rename(columns={'Magnitude': 'Mw'}, inplace=True)
            self.Q.drop(columns='Position',inplace=True)
            self.H = pd.DataFrame({
                "Date": self.Q["Date"].drop_duplicates().values,   # mêmes dates que les séismes
                "Inj_rate": 0.04,                                   # m3/s, même valeur sur toutes les lignes
            })
            
        elif loc == "Simulation2":
            self.Q = pd.read_excel("data/Sismicité_simulation2.xlsx")
            debut = pd.Timestamp("2000-01-01")        # date d'origine, à choisir (arbitraire)

            annees = self.Q["Date"].astype(float)
            self.Q["Date"] = debut + pd.to_timedelta(annees * 365.25, unit="D")
            
            self.Q['X'] = self.Q['Position'].str.strip("()").str.split(",").str[0].str.strip('np.float64()')
            self.Q['Y'] = self.Q['Position'].str.strip("()").str.split(",").str[1].str.strip(' np.float64()')
            self.Q['Z'] = self.Q['Position'].str.strip("()").str.split(",").str[2].str.strip(' np.float64(')
            for c in ["X", "Y", "Z"]:
                self.Q[c] = pd.to_numeric(self.Q[c], errors="coerce")
            self.Q.rename(columns={'Magnitude': 'Mw'}, inplace=True)
            self.Q.drop(columns=['Vitesse','Position','Longueur'],inplace=True)
            self.H = pd.DataFrame({
                "Date": self.Q["Date"].drop_duplicates().values,   # mêmes dates que les séismes
                "Inj_rate": 0.4,                                   # m3/s, même valeur sur toutes les lignes
            })
        elif loc == "Simulation3":
            self.Q = pd.read_excel("data/Sismicité_simulation3.xlsx")

            debut = pd.Timestamp("2000-01-01")        # date d'origine, à choisir (arbitraire)
            
            annees = self.Q["Date"].astype(float)
            self.Q["Date"] = debut + pd.to_timedelta(annees * 365.25, unit="D")

            self.Q.rename({'x':'X','y':'Y','z':'Z','Magnitude':'Mw'},axis=1,inplace=True)
            for c in ["X", "Y", "Z"]:
                self.Q[c] = pd.to_numeric(self.Q[c], errors="coerce")
            self.Q.rename(columns={'Magnitude': 'Mw'}, inplace=True)
            self.H = pd.DataFrame({
                "Date": self.Q["Date"].drop_duplicates().values,   # mêmes dates que les séismes
                "Inj_rate": 4,                                   # m3/s, même valeur sur toutes les lignes
            })
        elif loc == "Simulation4":
            self.Q = pd.read_excel("data/Sismicite_simulation4.xlsx")

            debut = pd.Timestamp("2000-01-01")        # date d'origine, à choisir (arbitraire)
            
            annees = self.Q["Instant"].astype(float)
            self.Q["Date"] = debut + pd.to_timedelta(annees * 365.25, unit="D")

            self.Q.rename({'x':'X','y':'Y','z':'Z','Magnitude':'Mw'},axis=1,inplace=True)
            for c in ["X", "Y", "Z"]:
                self.Q[c] = pd.to_numeric(self.Q[c], errors="coerce")
            self.Q.rename(columns={'Magnitude': 'Mw'}, inplace=True)
            dates = self.Q["Date"].drop_duplicates().sort_values().reset_index(drop=True)
            debit = 0.4                                          # m3/s, constant
            dt = dates.diff().dt.total_seconds().fillna(0)       # secondes écoulées depuis la date précédente

            self.H = pd.DataFrame({
                "Date": dates,
                "Inj_rate": debit,                               # m3/s
                "C_inj_volume": (debit * dt).cumsum(),           # volume cumulé injecté (m3)
            })
        elif loc == "Simulation5":
            self.Q = pd.read_excel("data/Sismicite_simulation5.xlsx")
    
            debut = pd.Timestamp("2000-01-01")        # date d'origine, à choisir (arbitraire)
    
            annees = self.Q["Instant"].astype(float)
            self.Q["Date"] = debut + pd.to_timedelta(annees * 365.25, unit="D")
    
            self.Q.rename({'x':'X','y':'Y','z':'Z','Magnitude':'Mw'},axis=1,inplace=True)
            for c in ["X", "Y", "Z"]:
                self.Q[c] = pd.to_numeric(self.Q[c], errors="coerce")
            self.Q.rename(columns={'Magnitude': 'Mw'}, inplace=True)
            self.H = pd.DataFrame({
                "Date": self.Q["Date"].drop_duplicates().values,   # mêmes dates que les séismes
                "Inj_rate": 0.4,                                   # m3/s, même valeur sur toutes les lignes
            })
        elif loc == "Bedretto":
            a = pd.read_csv("data/bedretto/bedretto_2021-11-17_seismes.csv")
            b = pd.read_csv("data/bedretto/bedretto_2022-01-26_seismes.csv")
            c = pd.read_csv("data/bedretto/bedretto_2022-02-09_seismes.csv")
            d = pd.read_csv("data/bedretto/bedretto_2022-02-16_seismes.csv")
            e = pd.read_csv("data/bedretto/bedretto_2022-03-02_seismes.csv")
            f = pd.read_csv("data/bedretto/bedretto_2022-03-23_seismes.csv")
            g = pd.read_csv("data/bedretto/bedretto_2022-03-30_seismes.csv")
            h = pd.read_csv("data/bedretto/bedretto_2022-06-22_seismes.csv")
            i = pd.read_csv("data/bedretto/bedretto_2022-07-06_seismes.csv")
            j = pd.read_csv("data/bedretto/bedretto_2023-02-08_seismes.csv")
            k = pd.read_csv("data/bedretto/bedretto_2023-03-14_seismes.csv")
            l = pd.read_csv("data/bedretto/bedretto_2023-07-12_seismes.csv")
            m = pd.read_csv("data/bedretto/bedretto_2023-08-03_seismes.csv")
            n = pd.read_csv("data/bedretto/bedretto_2023-08-10_seismes.csv")
            o = pd.read_csv("data/bedretto/bedretto_2023-09-05_seismes.csv")
            p = pd.read_csv("data/bedretto/bedretto_2023-12-05_seismes.csv")
            q = pd.read_csv("data/bedretto/bedretto_2024-04-05_seismes.csv")
            r = pd.read_csv("data/bedretto/bedretto_2024-04-11_seismes.csv")
            s = pd.read_csv("data/bedretto/bedretto_2024-04-15_seismes.csv")
            t = pd.read_csv("data/bedretto/bedretto_2024-07-11_seismes.csv")
            u = pd.read_csv("data/bedretto/bedretto_2024-08-26_seismes.csv")
            h1 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int7_Ph1_filtered.h5")
            h2 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int8_Ph1_filtered.h5")
            h3 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int9_Ph1_filtered.h5")
            h4 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int10_Ph1_filtered.h5")
            h5 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int11_Ph1_filtered.h5")
            h6 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int12_Ph1_filtered.h5")
            h7 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int13_Ph1_filtered.h5")
            h8 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase1/HydroData_Int14_Ph1_filtered.h5")
            h9 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2A/HydroData_Int8_Ph2_filtered.h5")
            h10 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2A/HydroData_Int9+10_Ph2_filtered.h5")
            h10.rename({'toptemperature.value': 'toptemperature','toppressure.value': 'toppressure'}, axis=1, inplace=True)
            h11 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2A/HydroData_Int11_Ph2_filtered.h5")
            h12 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2A/HydroData_Int12_Ph2_filtered.h5")
            h13 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2B/HydroData_Int11_Ph3_filtered.h5")
            h14 = pd.read_hdf("data/bedretto/HydroData_2022_2023/HydroData/Phase2B/HydroData_Int11_Ph3_filtered.h5")
            if date == 1 or date == -1 :
                self.date = "VALTER1"
                self.Q = pd.concat([a,b,c,d,e,f,g,h])
                self.H = pd.concat([h1,h2,h3,h4,h5,h6,h7,h8])
            elif date == 2 :
                self.Q = pd.concat([i,j,k,l,m,n,o,p,q,r])
                self.H = pd.concat([h9,h10,h11])
            elif date == 3 :
                self.Q = pd.concat([s,t])
                self.H = pd.concat([h12,h13])
            elif date == 4 :
                self.H = pd.concat([h14])
                self.Q = pd.concat([u])
            else :
                self.Q = pd.read_csv(f"data/bedretto/bedretto_{date}_seismes.csv")
            self.H = self.H.drop(columns=['time'])
            self.H.rename({'topflow': 'Inj_rate','bottompressure': 'bottompressure_r','toppressure': 'toppressure_r', 'toptemperature': 'toptemperature_r','bottomtemperature': 'bottomtemperature_r'}, axis=1, inplace=True)
            self.H['Inj_rate']= self.H['Inj_rate']
            self.H['Date']=self.H.index
       
            self.Q['Date']=pd.to_datetime(self.Q['Date'], format="%Y-%m-%dT%H:%M:%S.%fZ")
            self.Q = self.Q.drop(columns=['id','event','origin','event_type','evaluation_mode','method_id','author','rms','num_phase','mag_type'])
            self.Q["Mw"]=-2.25+0.66*self.Q["Mw"]
        self.Q = self.Q.sort_values(by='Date', ascending=True)
        if 'Lat' in self.Q.columns and 'X' not in self.Q.columns: 
            lat0 = self.Q['Lat'].mean()
            lon0 = self.Q['Long'].mean()
            R = 6371000
            self.Q['X'] = R * np.radians(self.Q['Long'] - lon0) * np.cos(np.radians(lat0))
            self.Q['Y'] = R * np.radians(self.Q['Lat'] - lat0)
        if 'Z' not in self.Q.columns:
            if 'Elevation' in self.Q.columns : 
                self.Q['Z']=self.Q['Elevation']
            elif 'Depth' in self.Q.columns : 
                self.Q['Z']=-self.Q['Depth']
        if hasattr(self, 'W') :
            if 'X' not in self.W.columns :
                lat0 = self.W['Lat'].mean()
                lon0 = self.W['Long'].mean()
                R = 6371000
                self.W['X'] = R * np.radians(self.W['Long'] - lon0) * np.cos(np.radians(lat0))
                self.W['Y'] = R * np.radians(self.W['Lat'] - lat0)
            if 'Z' not in self.W.columns:
                if 'Elevation' in self.W.columns : 
                    self.W['Z']=self.W['Elevation']
                elif 'Depth' in self.W.columns : 
                    self.W['Z']=-self.W['Depth']

    def tracer(self,x,dfx,y,dfy,show=True):
        fig, ax = plt.subplots()
        if dfx == 'H' :
            if dfy == 'H' :
                ax.scatter(self.H[x], self.H[y])
            elif dfy == 'Q' :
                ax.scatter(self.H[x], self.Q[y])
            elif dfy == 'W' :
                ax.scatter(self.H[x], self.W[y])
        elif dfx == 'Q' :
            if dfy == 'H' :
                ax.scatter(self.Q[x], self.H[y])
            elif dfy == 'Q' :
                ax.scatter(self.Q[x], self.Q[y])
            elif dfy == 'W' :
                ax.scatter(self.Q[x], self.W[y])
        elif dfx == 'W' :
            if dfy == 'H' :
                ax.scatter(self.W[x], self.H[y])
            elif dfy == 'Q' :
                ax.scatter(self.W[x], self.Q[y])
            elif dfy == 'W' :
                ax.scatter(self.W[x], self.W[y])
        ax.set_xlabel(x)
        ax.set_ylabel(y)
        if self.date == -1 :
            ax.set_title(f"{y} en fonction de {x} à {self.loc}")
        else :
            ax.set_title(f"{y} en fonction de {x} à {self.loc}, annnée {self.date}")
        if show == True :
            plt.show()
        else :
            None

    def traces_temporels(self,dfy):
        if dfy == 'H':
            for y in self.H.columns :
                self.tracer('Date','H',y,'H')
        elif dfy == 'Q':
            for y in self.Q.columns :
                self.tracer('Date','Q',y,'Q') 

    def magnitude_completude(self, show=True):
        """Détermination de la magnitude de complétude : 
        Magnitude pour laquelle N(Mw)=f(Mw) est maximum """
        if "Mw" in self.Q.columns :
            y,x = np.histogram(self.Q["Mw"], bins=50)
        elif "Ml" in self.Q.columns :
            y,x = np.histogram(self.Q["Ml"], bins=50)
        else :
            y,x = np.histogram(self.Q.index, bins=50)
        mi = max(y)
        indice = np.where(y==mi)
        if show == True :
            fig, ax = plt.subplots()
            ax.hist(self.Q["Mw"], bins=50, edgecolor="black")
            ax.set_xlabel("Mw")
            ax.set_ylabel("Nombre de séismes")
            ax.set_title("Distribution des séismes")
            plt.show()
        return x[indice]

    def distribution_mag(self, prediction=False, show = True) :
            """ - les lignes du début permettent d'avoir une colonne N qui
            correspond au nombre de séismes de magnitude supérieure à Mw 
            - gut = [-b,a] de Gutemberg-Richter
            - prediction permet d'avoir Gutemberg-Richter que à partir du premier dixième des évènements """
            c = 0
            if "Mw" in self.Q.columns :
                mag="Mw"
            elif "Ml" in self.Q.columns :
                mag="Ml" 
            else :
                return "La magnitude a un nom bizarre"
            self.Q = self.Q.sort_values(by=mag,ascending=False)
            b = self.Q[mag].value_counts(sort=False)
            self.Q["N"]=self.Q["X"]
            self.Q = self.Q.set_index(mag)   
            for i in range (len(b.index)) : #création de la colonne N(m>=Mw)
                c+=b.loc[b.index[i]]
                Mmin = b.index[i]
                self.Q.loc[Mmin,"N"] = c
            self.Q["logN"] = np.log10(self.Q["N"])
            mc = self.magnitude_completude(False)[0]
            lin = self.Q[self.Q.index >= mc]

            fig, ax1 = plt.subplots()
            ax1.scatter(self.Q.index,self.Q["logN"], label="données", color="royalblue", s=5)
            gut = np.polyfit(lin.index,lin["logN"],1)
            ax1.plot(self.Q.index, gut[0]*self.Q.index+gut[1], label = f"Gutemberg-Richter log(N)=a-bMw : a={gut[1]}, b={-gut[0]}", color="green", linewidth=2)
            if prediction == True :
                self.Q = self.Q.sort_values("Date")
                self.Q = self.Q.iloc[:1000]
                d = 0 
                self.Q["N1"]=self.Q["X"]
                for i in range (len(b.index)) : #création de la colonne N(m>=Mw)
                    d+=b.loc[b.index[i]]
                    Mmin = b.index[i]
                    self.Q.loc[Mmin,"N1"] = d
                self.Q["logN1"] = np.log10(self.Q["N1"])
                mc1 = self.magnitude_completude(False)[0]
                lin1 = self.Q[self.Q.index >= mc1]
                gut1 = np.polyfit(lin1.index,lin1["logN1"],1)
                ax1.scatter(self.Q.index,self.Q["logN"], label="données : premier dixième des dates", color="coral", s=5)
                ax1.plot(self.Q.index, gut1[0]*self.Q.index+gut1[1], label = f"Prédiction : a={gut1[1]}, b={-gut1[0]}", color="red", linewidth=2)
            ax1.set_xlabel("Magnitude")
            ax1.set_ylabel("Nombre de séismes (log(N))")
            ax1.set_title(f"Distribution de magnitudes {mag} à {self.loc}")
            ax1.legend()
            if show == True :
                plt.show()
            return gut

    def nbr_seismes(self,mag_min):
        gut = self.distribution_mag(False,False)
        N = 10**(gut[1]+gut[0]*mag_min)
        return N

    def migration(self, date_ini = -1, date_fin = -1, Mw_min = -10, wells = True): 
        '''Mettre en argument les dates sous forme de str | le booléen wells sert à afficher ou non les positions des puits'''

        if date_ini == -1 :
            date_ini = self.Q["Date"].min()
        if date_fin == -1 :
            date_fin = self.Q["Date"].max()

        if 'Mw' in self.Q.columns : 
            masque = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Mw"] > Mw_min)
        elif 'Ml' in self.Q.columns :
            masque = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Ml"] > Mw_min)
        print(masque)
        dfQ = self.Q[masque]

        fig = plt.figure(figsize=(8, 7))
        ax = fig.add_subplot(111, projection="3d")
        
        x=dfQ["X"]
        y=dfQ["Y"]
        z=dfQ["Z"]
        nx="X (en m)"
        ny="Y (en m)"
        nz="Z (en m)"

        date_num = mdates.date2num(dfQ["Date"])
        if 'Mw' in dfQ.columns : 
            tailles = np.clip(20 * 10 ** (0.4 * dfQ["Mw"]), 5, 600)
            col_mag = "Mw"
        elif 'Ml' in dfQ.columns :
            tailles = np.clip(20 * 10 ** (0.4 * dfQ["Ml"]), 5, 600)
            col_mag = "Ml"

        sc = ax.scatter(x, y, z, c=date_num, s=tailles, cmap="coolwarm")
        ax.set_xlabel(nx)
        ax.set_ylabel(ny)
        ax.set_zlabel(nz)

        if wells :
            dfW = self.W
            xW=dfW["X"]
            yW=dfW["Y"]
            if "Z" in dfW.columns : 
                zW=dfW["Z"]
                ax.scatter(xW, yW, zW, marker="*", s=300, c="red", edgecolor="k", linewidth=0.8, zorder=10)
            else :
                zmin, zmax = ax.get_zlim()
                for i in range(len(dfW['X'])):
                    ax.plot([xW.iloc[i], xW.iloc[i]], [yW.iloc[i], yW.iloc[i]], [zmin, zmax], color="red", linewidth=1.5, linestyle="--")
        
        cbar = fig.colorbar(sc, ax=ax, label = "Date", shrink = 0.6)
        tick_dates = pd.date_range(dfQ["Date"].min(), dfQ["Date"].max(), periods=6)
        cbar.set_ticks(mdates.date2num(tick_dates))
        cbar.set_ticklabels(tick_dates.strftime("%Y-%m-%d"))
        plt.show()

    def integrate(self,df='H',col='Inj_rate'):
        '''renvoie une intégrale de la colonne col'''
        if df == 'Q':
            return (self.Q['Date'].diff().dt.total_seconds()*self.Q[col]/3600).fillna(0)
        elif df == 'H':
            return (self.H['Date'].diff().dt.total_seconds()*self.H[col]/3600).fillna(0)
    
    def hydrogeologic(self,freq,aggQ='count',aggH='mean',colQ='X',colH='C_inj_volume', unitQ = "" , unitH = "", minH= None, minQ= None, maxH=None, top=False, affiche = False, save=False):
        '''renvoie une table contenant des données hydro- et géologiques indexée par des dates à une fréquence freq
        top doit être True si la tendance doit être calculée sur le 90 percentile haut glissant'''
        import re

        def _agg(resampler, agg):
            """Renvoie une fonction sans argument qui applique l'agrégation `agg`.
            agg peut être : un nom de méthode ('mean', 'count'...), un texte 'quantile(0.9)',
            ou une fonction (par exemple lambda s: s.quantile(0.9))."""
            if callable(agg):
                return lambda: resampler.agg(agg)
            m = re.fullmatch(r"quantile\(([\d.]+)\)", agg.replace(" ", ""))
            if m:
                q = float(m.group(1))
                return lambda: resampler.quantile(q)
            return getattr(resampler, agg)
        if minQ == None:
            methodeQ = _agg( self.Q[['Date',colQ]].resample(freq, on='Date') , aggQ )
        else :
            dfQ = self.Q[self.Q[colQ] >= minQ]
            methodeQ = _agg(dfQ[['Date',colQ]].resample(freq, on='Date') , aggQ )
        if minH == None and maxH==None:
            methodeH = _agg( self.H[['Date',colH]].resample(freq, on='Date') , aggH )
        else:
            dfH = self.H
            if minH != None:
                dfH = dfH[dfH[colH] >= minH]
            if maxH != None:
                dfH = self.H[dfH[colH] <= maxH]
            methodeH = _agg( dfH[['Date',colH]].resample(freq, on='Date') , aggH )
        if not affiche:
            return pd.merge( methodeQ() , methodeH() ,how='outer', on='Date')
        else:
            df = pd.merge( methodeQ() , methodeH() ,how='outer', on='Date').dropna()
            fig, ax = plt.subplots()
            ax.scatter(df[colH], df[colQ], color="royalblue", s=5)
            ax.set_ylabel("90e percentile de la distance (en m)")
            if minH == None:
                ax.set_xlabel("Volume injecté (en m3)")
            else :
                ax.set_xlabel(f"{aggH} de {colH} {unitH} (>{minH})")
            

            if top:
                df2 = df.set_index(colH).sort_index().rolling(window=5).quantile(0.9).dropna()
                x_fit = df2.index.to_numpy(dtype=float)
                y_fit = df2[colQ].to_numpy(dtype=float)
            else:
                x_fit = df[colH].to_numpy(dtype=float)
                y_fit = df[colQ].to_numpy(dtype=float)

            # Ajustement y = a*sqrt(x) par moindres carrés (a minimise l'erreur quadratique)
            ok = np.isfinite(x_fit) & np.isfinite(y_fit) & (x_fit >= 0)
            sx = np.sqrt(x_fit[ok])
            a = np.sum(sx * y_fit[ok]) / np.sum(sx**2)

            # Courbe tracée sur une grille régulière
            xs = np.linspace(max(df[colH].min(), 0), df[colH].max(), 200)
            ax.plot(xs, a * np.sqrt(xs),
                    label=f"modèle d = a·√(V) : a = {a:.3g}",
                    color="coral", linewidth=2)
            ax.set_title(f"90e percentile de la distance aux premiers événements en fonction du volume injecté à {self.loc} en {self.date} sur toute la période d'exploitation \n données aggrégées sur 3h")
            ax.legend()
            if save:
                 fig.savefig(f"{self.date}_{self.loc}_{aggQ}_{colQ} sur {aggH}_{colH} full_time.pdf", bbox_inches="tight")
            plt.show()

    def calcul_distance(self, date_ini = -1, date_fin = -1, Mw_min = -10):
        if date_ini == -1 :
            date_ini = self.Q["Date"].min()
        if date_fin == -1 :
            date_fin = self.Q["Date"].max()

        if 'Mw' in self.Q.columns :  
            masque = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Mw"] > Mw_min)
        elif 'Ml' in self.Q.columns :
            masque = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Ml"] > Mw_min)
        dfQ = self.Q[masque]

        x=dfQ["X"]
        y=dfQ["Y"]
        z=dfQ["Z"]
        if 'Mw' in dfQ :    Mw=dfQ["Mw"]
        elif 'Ml' in dfQ :    Mw=dfQ["Ml"]


        def barycentre(x,y,z,Mw,n):
            x0,y0,z0,N=0,0,0,0
            for i in range(n):
                x0+=x.iloc[i]*(Mw.iloc[i]+10) # On veut éviter qu'une magnitude négative fausse la pondération
                y0+=y.iloc[i]*(Mw.iloc[i]+10)
                z0+=z.iloc[i]*(Mw.iloc[i]+10)
                N += (Mw.iloc[i]+10)
            return x0/N, y0/N, z0/N


        a = len(x)//200 + 1
        O = barycentre(x,y,z,Mw,a)

        return dfQ["Date"], np.sqrt((x-O[0])**2 + (y-O[1])**2 + (z-O[2])**2), Mw


    def col_essaim(self,date_ini = -1, date_fin = -1, Mw_min = -10):
        self.Q["Taille_essaim"] = self.taille_essaim(date_ini,date_fin,Mw_min)


    
    def col_distance(self) : 
        self.Q["Distance"] = self.calcul_distance()[1]
    
    def migration_distance(self, date_ini = -1, date_fin = -1, Inj_rate = True, Inj_volume = True):
        def fenetre_percentile(L,n):
            L2 = []
            for i in range(len(L) - n + 1):
                p90 = np.percentile(L[i:i+n], 90)
                L2.append(p90)
            return L2

        fig, ax = plt.subplots(2,1)

        fig.suptitle(f"Séismes : {self.loc} {self.date}", fontsize=16)

        date1=self.calcul_distance(date_ini, date_fin)[0]
        dist_mw1=self.calcul_distance(date_ini, date_fin)[1]
        Mw1=self.calcul_distance(date_ini, date_fin)[2]




        if hasattr(self, 'H') :
            if date_ini == -1 :
                date_ini = self.Q["Date"].min()
            if date_fin == -1 :
                date_fin = self.Q["Date"].max()
            masqueH = (self.H["Date"] >= date_ini) & (self.H["Date"] < date_fin)
            dfH = self.H[masqueH]
            for a in ax[:]:
                Inj=[]
                if "Inj_rate" in dfH :
                    Inj=dfH["Inj_rate"]
                elif "Inj_rate_r" in dfH : 
                    Inj=dfH["Inj_rate_r"]
                elif "Inj_rate_r1" in dfH : 
                    Inj=dfH["Inj_rate_r1"]
                elif "Inj_rate_r2_a" in dfH :
                    Inj=dfH["Inj_rate_r2_a"] + dfH["Inj_rate_r2_b"]
                elif "Inj_rate_4" in dfH :
                    Inj=dfH["Inj_rate_4"]


                if len(Inj)>0 and Inj_rate:
                    ax2 = a.twinx()
                    ax2.plot(dfH["Date"], Inj, color="tab:red")
                    ax2.set_ylabel("Débit d'injection (en m3/h)", color="tab:red")

                if "C_inj_volume" in dfH and Inj_volume:
                    ax3 = a.twinx()
                    ax3.plot(dfH["Date"], dfH["C_inj_volume"], color="tab:green")
                    ax3.set_ylabel("Volume injecté (en m3)", color="tab:green")

        front1 = fenetre_percentile(dist_mw1, 100)

        sc = ax[0].scatter(date1, dist_mw1)
        ax[0].set_xlabel("Date")
        ax[0].set_ylabel("Distance aux premiers événements (en m)")

        n =100
        front1 = fenetre_percentile(dist_mw1, n)

        dates = date1.iloc[n-1:]            # date de fin de chaque fenêtre
        ax[1].plot(dates, front1)
        ax[1].set_xlabel("Evolution du 90e percentile")


        plt.show()      

    def nb_evt(self):
        nb_evt=[i for i in range(len(self.Q))]
        self.Q['nb_evt']=nb_evt

    def affichage_cum(self):
        self.nb_evt()
        fig, ax1 = plt.subplots()
            
        ax1.plot(self.Q['Date'], self.Q['nb_evt'], color='blue')
        ax1.set_ylabel('nb evt', color='blue')
        
        df = self.Q[self.Q['Mw'] > 2]
        ax2 = ax1.twinx()
        ax2.scatter(df['Date'], df['Mw'], color='red')
        ax2.set_ylabel('Magnitude (Mw > 2)', color='red')
        
        plt.show()

    def evol_nb_evt(self, coef_lissage, lim_mw = 2, lim_ml = 1): 
        self.nb_evt()

        self.Q['diff'] = self.Q['Date'].diff(coef_lissage).dt.total_seconds()
        self.Q['pente'] = 1/self.Q['diff']
        
        fig, ax1 = plt.subplots()
            
        ax1.plot(self.Q['Date'], self.Q['nb_evt'], color='blue')
        ax1.set_ylabel('nb evt', color='blue')
        ax1.set_yticks([])

        if 'Mw' in self.Q.columns:
            df = self.Q[self.Q['Mw'] > lim_mw]
            ax2 = ax1.twinx()
            ax2.scatter(df['Date'], df['Mw'], color='lightcoral')
            ax2.set_ylabel('Magnitude >' + str(lim_mw), color='lightcoral')
        if 'Ml' in self.Q.columns:
            df = self.Q[self.Q['Ml'] > lim_ml]
            ax2 = ax1.twinx()
            ax2.scatter(df['Date'], df['Ml'], color='indianred')
            ax2.set_ylabel('Magnitude_l >' + str(lim_ml), color='indianred')
            ax2.yaxis.tick_left()

        ax4 = ax1.twinx()
        ax4.plot(self.Q['Date'], self.Q['pente'], color='orange')
        ax4.set_ylabel('pente', color='orange')
       
        
        handles, labels = [], []
        for ax in fig.axes:
            # Récupère le tracé de l'axe (plot dans lines, scatter dans collections)
            artists = list(ax.lines) + list(ax.collections)
            if artists and ax.get_ylabel():
                handles.append(artists[0])
                labels.append(ax.get_ylabel())
                ax.set_ylabel('')  # Retire le label du bord du graphique
        
        ax1.legend(handles, labels, loc='upper left', bbox_to_anchor=(1.02, 1))
        fig.subplots_adjust(right=0.75)
        plt.show()

    def nb_evt_p(self):
        mw_vals=self.Q['Mw'].fillna(0).tolist()
        nb_evt_p=[0]
        for i in range (1, len(self.Q)):
            nb_evt_p.append(nb_evt_p[i-1]+mw_vals[i]+6)
        self.Q['nb_evt_p']=nb_evt_p
        
    def affichage_cum_p(self):
        self.nb_evt_p()

        fig, ax1 = plt.subplots()
        
        ax1.plot(self.Q['Date'], self.Q['nb_evt_p'], color='green')
        ax1.set_ylabel('nb evt pondéré', color='green')
        
        df = self.Q[self.Q['Mw'] > 2]
        ax2 = ax1.twinx()
        ax2.scatter(df['Date'], df['Mw'], color='red')
        ax2.set_ylabel('Magnitude (Mw > 2)', color='red')
        
        plt.show()

    def evol_nb_evt_p(self, coef_lissage, lim_mw = 2, lim_ml = 1): 
        self.nb_evt_p()

        self.Q['diff'] = self.Q['Date'].diff(coef_lissage).dt.total_seconds()
        self.Q['diff_nb_evt_p'] = self.Q['nb_evt_p'].diff(coef_lissage)
        self.Q['pente'] = self.Q['diff_nb_evt_p']/self.Q['diff']
        
        fig, ax1 = plt.subplots()
            
        ax1.plot(self.Q['Date'], self.Q['nb_evt_p'], color='blue')
        ax1.set_ylabel('nb evt', color='blue')
        ax1.set_yticks([])

        if 'Mw' in self.Q.columns:
            df = self.Q[self.Q['Mw'] > lim_mw]
            ax2 = ax1.twinx()
            ax2.scatter(df['Date'], df['Mw'], color='lightcoral')
            ax2.set_ylabel('Magnitude >' + str(lim_mw), color='lightcoral')

        ax4 = ax1.twinx()
        ax4.plot(self.Q['Date'], self.Q['pente'], color='orange')
        ax4.set_ylabel('pente', color='orange')
       
        
        handles, labels = [], []
        for ax in fig.axes:
            # Récupère le tracé de l'axe (plot dans lines, scatter dans collections)
            artists = list(ax.lines) + list(ax.collections)
            if artists and ax.get_ylabel():
                handles.append(artists[0])
                labels.append(ax.get_ylabel())
                ax.set_ylabel('')  # Retire le label du bord du graphique
        
        ax1.legend(handles, labels, loc='upper left', bbox_to_anchor=(1.02, 1))
        fig.subplots_adjust(right=0.75)
        plt.show()


    def masque_date_mw(self, date_ini, date_fin, mw_min = -10, mw_max = 10):
        if "Mw" in self.Q :
            masqueH = (self.H["Date"] >= date_ini) & (self.H["Date"] < date_fin)
            masqueQ = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Mw"] > mw_min) &(self.Q["Mw"] < mw_max)
        elif "Ml" in self.Q :
            masqueH = (self.H["Date"] >= date_ini) & (self.H["Date"] < date_fin)
            masqueQ = (self.Q["Date"] >= date_ini) & (self.Q["Date"] < date_fin) & (self.Q["Ml"] > mw_min) &(self.Q["Ml"] < mw_max)
                
        self.Q = self.Q[masqueQ]
        self.H = self.H[masqueH]



# data("Rittershoffen").migration_distance() # faible tendance globale
# data("Vendenheim",2019).migration_distance(date_ini="2019-01", date_fin="2019-11") # pas de tendance globale, bonnes tendances locales
# data("Vendenheim",2020).migration_distance(date_ini="2020-09", date_fin="2021-02") # pas de tendance globale, bonnes tendances locales 
# data("Gross-schoenebeck").migration_distance() # pas de tendance globale, bonnes tendances locales
# data("Soultz-sous-foret",1993).migration_distance() # marche pas
# data("Soultz-sous-foret",2000).migration_distance() # bonne tendance globale
# data("Soultz-sous-foret",2003).migration_distance() # pas de tendance
# data("Soultz-sous-foret",2004).migration_distance() # bonne tendance globale
# data("Soultz-sous-foret",2005).migration_distance() # pas de tendance globale, faibles tendances locales
# data("Californie", 1969).migration_distance() # pas de tendance
# data("Californie", 2007).migration_distance() # bonne tendance globale, bonnes tendances locales
# data("Cooper_bassin",2003).migration_distance() # bonne tendance globale, bonnes tendances locales
# data("Cooper_bassin",2005).migration_distance() # faible tendance globale
# data("Cooper_bassin",2012).migration_distance() # bonne tendance globale, bonnes tendances locales
# data("St-Gallen").migration_distance() # bonne tendance globale



def variations_b(abscisse="b",y="Inj_rate",show=True,df=False) :
    """ Trace de x en fonction de y
    - x possibles : "a", "b","a/b"
    - y possibles : "Inj_rate", "Inj_volume", "Durée_stimulation", "Mw" """
    df_b = pd.read_csv("liste_lieux_avec_b_et_a.csv")
    df_b["b"] = - df_b["b"]
    df_b[f"{y}_max"] = df_b["b"]
    if abscisse == "a/b" :
        df_b["a/b"] = df_b["a"]/df_b["b"]
    if y == "Durée_stimulation" :
        for x in df_b.index : 
            df1 = data(df_b.loc[x,"Lieu"],df_b.loc[x,"Date"]).Q
            df_b.loc[x,f"{y}_max"] = np.ptp(df1["Date"]).total_seconds()
    elif y == "Mw" :
        for x in df_b.index :
            if "Mw" in data(df_b.loc[x,"Lieu"],df_b.loc[x,"Date"]).Q.columns :
                df_b.loc[x,f"{y}_max"] = (data(df_b.loc[x,"Lieu"],df_b.loc[x,"Date"]).Q["Mw"]).max()
            else :
                df_b.loc[x,f"{y}_max"] = (data(df_b.loc[x,"Lieu"],df_b.loc[x,"Date"]).Q["Ml"]).max()
    else :
        df_b = df_b[df_b["Lieu"]!="Soultz-sous-foret"] # rates à Soultz en 1/s ...
        for x in df_b.index :
            if df_b.loc[x,"Lieu"]!="St-Gallen" and df_b.loc[x,"Lieu"]!="Rittershoffen":
                df_b.loc[x,f"{y}_max"] = 0
                L = data(df_b.loc[x,"Lieu"],df_b.loc[x,"Date"])
                if "Inj_rate" in L.H.columns :
                    if y == "Inj_rate" :
                        df_b.loc[x,f"{y}_max"] = L.H[y].max()
                    elif y =="Inj_volume" :
                        df_b.loc[x,f"{y}_max"] = L.integrate().sum()
                if "Inj_volume" in L.H.columns and y == "Inj_volume" :
                    df_b.loc[x,f"{y}_max"] = L.H[y].max()
    if show == True :
        fig,ax = plt.subplots()
        ax.scatter(df_b[f"{y}_max"],df_b[abscisse])
        ax.set_ylabel(abscisse)
        ax.set_xlabel(f"{y}_max")
        ax.set_title(f"Tracé de {abscisse} en fonction de {y}")
        plt.show()
    if df == True :
        print(df_b)


#data("Simulation1").migration_distance()
#data("Simulation2").migration_distance()

#data("Simulation3").migration_distance()



RIT=data("Rittershoffen")
VEN2019=data("Vendenheim",2019)
VEN2020=data("Vendenheim",2020)
GRO=data("Gross-schoenebeck")
SSF1993=data("Soultz-sous-foret",1993)
SSF2000=data("Soultz-sous-foret",2000)
SSF2003=data("Soultz-sous-foret",2003)
SSF2004=data("Soultz-sous-foret",2004)
SSF2005=data("Soultz-sous-foret",2005)
CAL1969=data("Californie", 1969)
CAL2007=data("Californie", 2007)
COB2003=data("Cooper_bassin",2003)
COB2005=data("Cooper_bassin",2005)
COB2012=data("Cooper_bassin",2012)
STG=data("St-Gallen")

RIT.col_distance() # pas d'hydro
VEN2019.col_distance() # pas de C_inj_volume
VEN2020.col_distance() # pas de C_inj_volume
GRO.col_distance() # pas de C_inj_volume
SSF1993.col_distance() # pas de C_inj_volume
SSF2000.col_distance() # pas de C_inj_volume
SSF2003.col_distance() # pas de C_inj_volume
SSF2004.col_distance() # RESULTAT
SSF2005.col_distance() # RESULTAT
CAL1969.col_distance() # marche pas
CAL2007.col_distance() # RESULTAT PAS OUF
COB2003.col_distance() # RESULTAT
COB2005.col_distance() # RESULTAT PAS OUF
COB2012.col_distance() # RESULTAT PAS OUF
STG.col_distance() # pas d'hydro

# RIT.migration_distance() # pas d'hydro
# VEN2019.migration_distance() # pas de C_inj_volume
# VEN2020.migration_distance() # pas de C_inj_volume
# GRO.migration_distance() # pas de C_inj_volume
# SSF1993.migration_distance() # pas de C_inj_volume
#SSF2000.migration_distance() # pas de C_inj_volume
#SSF2003.migration_distance() # pas de C_inj_volume
#SSF2004.migration_distance() # RESULTAT               BOTH
#SSF2005.migration_distance() # RESULTAT
#CAL1969.migration_distance() # marche pas
#CAL2007.migration_distance() # RESULTAT PAS OUF
#COB2003.migration_distance() # RESULTAT                 BOTH
#COB2005.migration_distance() # RESULTAT PAS OUF             BOTH    
#COB2012.migration_distance() # RESULTAT PAS OUF             BOTH
#STG.migration_distance() # pas d'hydro



#SSF2004.Q.col_essaim()

# SSF2005.masque_date_mw(date_ini = SSF2005.Q["Date"].min(), date_fin = "02-12-2005")
# SSF2004.masque_date_mw(date_ini = SSF2004.Q["Date"].min(), date_fin = "16-09-2004")
# COB2003.masque_date_mw(date_ini = "2003-11-28", date_fin = "2003-12-10")
# COB2005.masque_date_mw(date_ini = COB2005.Q["Date"].min(), date_fin = "2005-09-19")
#CAL2007.hydrogeologic(freq = "3h", aggQ="quantile(0.9)",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True) 

# COB2005.migration_distance()
# SSF2004.hydrogeologic(freq = "3h", aggQ="quantile(0.9)",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True) 
# SSF2005.hydrogeologic(freq = "3h", aggQ="max",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True) 
# COB2003.hydrogeologic(freq = "3h", aggQ="quantile(0.9)",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True) 

# COB2005.hydrogeologic(freq = "12h", aggQ="quantile(0.9)",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True) 


SIM4 = data("Simulation4")
SIM4.col_distance()
SIM4.migration_distance()
SIM4.masque_date_mw(date_ini = SIM4.Q["Date"].min(), date_fin = "2000-01-05")

SIM4.hydrogeologic(freq = "3h", aggQ="quantile(0.9)",aggH="max",colQ = "Distance", colH = 'C_inj_volume', unitQ = "m", unitH = "m3",top = False, affiche = True, save = True)