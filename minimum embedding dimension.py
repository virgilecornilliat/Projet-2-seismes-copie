from donnees import data 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# +
#implémentation de la méthode décrite dans Practical method for determining the minimum embedding dimension
#of a scalar time series pour les catalogues pandas de séismes.
#Comme proposé par le papier, ces suites étant discrètes dans le temps, on prendra tau=1
# +
#utiliser resample intelligemment pour faire les Y listes
#vectoriser les fonctions


# +
def mag_sur_temps(X,tau,col="Mw"):
    '''pour X dataframe sismique'''
    df = X[['Date',col]].resample(tau, on='Date').max().reset_index(drop=True)
    return df.fillna(df.min()-1)[col]

def nb_sur_temps(X,tau):
    '''pour X dataframe datée'''
    return X.resample(tau, on='Date').count()['X']


# -

def make_y_list(X,d):
    '''renvoie les time delay vectors depuis la pd.series X pour la dimension d'''
    return np.array([[X.iloc[i+k] for k in range (0,d)] for i in range (0,len(X)-(d-1))])

def dist(Y1,Y2):
    '''détermine la norme infinie de Y1-Y2'''
    D=abs(Y2-Y1)
    return np.max(D,axis=len(D.shape)-1)

def find_NN_list(Y):
    '''Y liste des vecteurs. Renvoie la liste des couples indices,ditance des plus proches voisins de
    chaque élément de la liste Y dans Y dans l'ordre'''
    taille=len(Y)
    n=np.empty((taille,2)) #future liste des indices
    for k in range(taille):
        distances=dist(Y[k],np.delete(Y,k,axis=0))
        i = np.argmin(distances)
        d = distances[i]
        if i<=k:
            i+=1
        n[k] = [i,d]
    return n

def make_a_array(n,Y):
    '''renvoie la liste des a(i,d) les rapports de la distance du plus proche voisin du vecteur i
    en dimension d+1 sur la distance du plus proche voisin en dimension d
    n les indices et distances en dimension d, des plus proches voisins en dimension d
    Y les vecteurs en dimension d+1'''
    l = len(Y)-1
    return np.array([dist(Y[i],Y[min(l,int(n[i,0]))])/n[i,1] if n[i,1]!= 0 else 1 if dist(Y[i],Y[int(n[i,0])])==0 else 10 for i in range(len(n)-1)])

def make_E_list(Ys,Ns,D):
    '''
    renvoie les différentes valeurs de E pour Ys la liste des listes de vecteurs
    obtenus pour différentes dimensions
    '''
    return [np.mean(make_a_array(Ns[d],Ys[d+1])) for d in range(D)]

def main(D,X):
    '''
    liste des rapports E(d+1)/E(d)
    '''
    #determine la liste E1
    Ys=[make_y_list(X,d) for d in range (1,D+1)]
    Ns=[find_NN_list(Y) for Y in Ys]
    Ys.append(make_y_list(X,D+1))
    E=make_E_list(Ys,Ns,D)
    E1=[E[d+1]/E[d] for d in range(D-1)]

    #determine E* pour la distinction du stochastique
    long=len(X)
    Estars=[ np.mean( np.array([abs(X.iloc[i+1]-X.iloc[int(Ns[d][i,0])]) for i in range(long-1-d) ])) for d in range(1,D) ]
    E2=[Estars[d+1]/Estars[d] for d in range(D-2)]

    #affiche les résultats
    plt.plot(np.arange(D-1),E1,'b-')
    plt.plot(np.arange(D-2),E2,'r-')
    plt.show()

def calcul_nb (df,Dmax,tau):
    main(Dmax,nb_sur_temps(df,tau))


def calcul_mag (df,Dmax,tau,colo='Mw'):
    main(Dmax,mag_sur_temps(df,tau,colo))


calcul_mag(data('Cooper_bassin',2005).Q,30,'2h','Ml')

# +
#pour la magnitude max
#stab vendenheim à 15, cooper à 13
# -


