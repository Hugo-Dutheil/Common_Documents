import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

VerreSeul = np.array([
    [22.6, 22.6, 22.7,23.1,23.5,23.8,24.2,24.5,25.,25.2,25.6,25.9,26.2,26.5,26.7,26.9,27.2,27.4,27.7,27.9,28.2,28.3,28.6,28.8,28.9,29.2,29.3,29.6,29.7,29.8,29.9,30.2,30.3,30.4,30.5,30.6,30.9,31.,31.1,31.2,31.3],
    [22.,22.,22.1,22.2,22.5,22.6,22.7,22.9,23.1,23.3,23.4,23.6,23.7,24.,24.1,24.2,24.4,24.6,24.7,24.8,25.1,25.2,25.3,25.4,25.5,25.8,25.9,26.,26.1,26.2,26.3,26.5,26.6,26.7,26.7,26.9,26.9,27.1,27.2,27.3,27.4],
    [21.5,21.5,21.5,21.5, 21.5,21.6,21.6,21.6,21.6,21.6,21.7,21.7,21.7,21.9,21.9,21.9,21.9,22.,22.,22., 22.1,22.1,22.1,22.1,22.2,22.2,22.3,22.3,22.3,22.4,22.4,22.4,22.6,22.6,22.6,22.7,22.7,22.7,22.8,22.8,22.8],
    [21.8,21.8,21.8,21.8,21.9,21.9,22.,22.,22.2,22.3,22.3,22.4,22.5,22.6,22.7,22.8,22.8,23.231,23.2,23.3,23.4,23.5,23.6,23.6,23.7,23.8,23.9,23.9,24.1,24.2,24.3,24.3,24.3,24.4,24.4,24.6,24.7,24.7,24.8,24.8,24.9]
])
VerreSeul += np.ones_like(VerreSeul)*273.15
print(len(VerreSeul[0]), len(VerreSeul[1]), len(VerreSeul[2]), len(VerreSeul[3]))

VerreDouble = np.array([
    [25.8,25.8,25.9,26.3,26.6,26.9,27.3,27.7,27.9,28.2,28.6,28.7,28.9,29.3,29.4,29.7,29.8,30.1,30.2,30.4,30.5,30.8,30.9,31.1,31.2,31.3,31.4,31.5,31.7,31.8,31.9,32.,32.,32.1,32.3,32.4,32.5,32.6,32.6,32.7,32.8],
    [24.6,24.6,24.6,24.6,24.7,24.8,24.9,25.1,25.2,25.3,25,25.5,25.6,25.8,25.9,25.9,26.,26.1,26.2,26.3,26.4,26.6,26.6,26.7,26.8,26.9,26.9,27.1,27.2,27.2,27.3,27.4,27.4,27.5,27.5,27.6,27.6,27.7,27.8,27.9,27.9],
    [22.1,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.6,22.6,22.7,22.7,22.8,22.8,22.8,22.8,22.9,22.9,23.1,23.1,23.1,23.1,23.1,23.2,23.2,23.2,23.2,23.2,23.3,23.3,23.3,23.3,23.4,23.4,23.4,23.4],
    [23.7,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.9,23.9,24.1,24.1,24.1,24.2,24.2,24.2,24.2,24.4,24.5,24.5,24.6,24.6,24.6,24.6,24.7,24.7,24.7, 24.8,24.8,25.,25.,25.,25.,25.2,25.2,25.3,25.3]
])

VerreDouble += np.ones_like(VerreDouble)*273.15
print(len(VerreDouble[0]), len(VerreDouble[1]), len(VerreDouble[2]), len(VerreDouble[3]))
print(np.shape(VerreDouble))
doubleVitrage = np.array([
    [26.5,26.9,27.1,27.4, 27.7,28.,28.3,28.7,28.9,29.1,29.4,29.7,29.8,30.,30.2,30.3,30.6,30.7,31.,31.1,31.2,31.3,31.4,31.7,31.8,31.9,32.1,32.2,32.3,32.4,32.6,32.7,32.8,32.9,32.9,33.,33.1,33.3,33.4,33.4,33.5],
    [24.1,24.2,24.3,24.6,24.8,24.9,25.1,25.3,25.6,25.7,25.8,26.,26.3,26.4,26.6,26.7,26.8,27.1,27.2,27.3,27.6,27.7,27.8,27.8,28.1,28.2,28.3,28.4,28.6,28.7,28.8,28.9,28.9,29.1,29.2,29.3,29.4,29.5,29.5,29.6,29.7],
    [22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,23.,23.,23.,23.,23.,23.,23.,23.,23.1,23.1,23.1],
    [22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,23.,23.,23.,23.,23.,23.1,23.1,23.1,23.1,23.2,23.2,23.2,23.2,23.3,23.3,23.3,23.4,23.4,23.4,23.6,23.6,23.6,23.7,23.7,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.9,23.9]
])
doubleVitrage += np.ones_like(doubleVitrage)*273.15
print(len(doubleVitrage[0]), len(doubleVitrage[1]), len(doubleVitrage[2]), len(doubleVitrage[3]))
print(np.shape(doubleVitrage))
aluminium = np.array([
    [27.5,27.8,28.,28.4,28.8, 29.2,29.5,29.9,30.2,30.4,30.8,31.,31.2,31.5,31.7,31.8,32.1,32.3,32.4,32.7,32.8,32.9,33.2,33.3,33.4,33.6,33.7,33.8,33.9,34.,34.2,34.3,34.4,34.5,34.6,34.8,34.9,34.9,35.,35.2,35.3],
    [27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.4,27.4,27.4,27.5,27.5,27.5,27.6,27.6,27.7,27.7,27.8,27.8,27.9,27.9,27.9,28.1,28.1,28.2,28.2,28.2,28.3,28.3,28.4,28.4,28.4,28.6,28.6,28.7,28.7],
    [24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.6,24.6,24.6,24.6,24.6,24.6,24.6,24.6],
    [27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.1,27.1,27.1,27.1,27.2,27.2,27.4,27.4,27.4,27.5,27.5,27.5,27.6,27.6,27.7,27.7,27.7,27.8,27.8,27.9,27.9,27.9,28.1,28.1,28.1,28.2,28.2,28.2]
])
aluminium += np.ones_like(aluminium)*273.15
print(np.shape(aluminium))

# Sous vide

cuivreBar = np.array([
    [22.6,22.6,22.,21.5,21.2,21.,21.,20.7,20.6,20.6,20.6,20.7,20.8,20.9,21.1,21.1,21.2,21.3,21.4,21.6,21.7],
    [22.4,19.9,17.6,15.7,14.4,13.7,13.1,12.4,12.1,11.8,11.7,11.6,11.3,11.3,11.3,11.3,11.3,11.3,11.4,11.4,11.6]
])
cuivreBar += np.ones_like(cuivreBar)*273.15
print(np.shape(cuivreBar))
laitonBar = np.array([
    [24.2,24.6,24.8,25.1,25.6,26.,26.4,26.8,27.2,27.6,27.9,28.3,28.7,29.1,29.4,29.9,30.4,30.8,31.2,31.6,31.8],
    [22.7,19.3,17.5,15.4,13.9,13.,12.1,11.7,11.3,11.1,10.7,10.4,10.3,10.2,10.2,10.2,10.3,10.4,10.6,10.8,10.9]
])
laitonBar += np.ones_like(laitonBar)*273.15
print(np.shape(laitonBar))
aluminiumBar = np.array([
    [26.1,26.1,26.1,25.9,26.1,26.2,26.5,26.8,27.,27.3,27.5,27.9,28.1,28.3,28.4,28.6,28.8,29.1,29.3,29.7,29.9],
    [23.1,21.7,19.9,18.2,17.2,16.4,16.1,15.8,15.7,15.7,15.7,15.9,15.8,15.3,14.9,14.7,14.6,14.4,14.4,14.7,15.1]
])
aluminiumBar += np.ones_like(aluminiumBar)*273.15
print(np.shape(aluminiumBar))
acierBar = np.array([
    [29.1,29.1,29.3,29.9,30.7, 31.4, 32.1, 32.8, 32.6, 34.1, 34.6, 35.2, 35.8, 36.3, 36.9, 37.4, 38., 38.5, 39.2, 39.6, 40.1],
    [23.6,22.8,20.6,18.3,16.7, 15.5, 14.4, 13.5, 13., 12.4, 11.7, 11.2, 10.7, 10.4, 10.2, 10.1, 9.9, 9.9, 9.9, 9.9, 10.1]
])
acierBar += np.ones_like(acierBar)*273.15
print(np.shape(acierBar))


def tempError(T):
   return 0.05
   #return (0.7 + 0.001*(T-273.15))
def Yerror (T) :
    vectFunc=np.vectorize(tempError)
    return vectFunc(T)

fig, VerreSeulGraph = plt.subplots(constrained_layout=True)
VerreSeulGraph.errorbar(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[0], xerr= 0., yerr=Yerror(VerreSeul[0]), fmt='x', c='b', capsize=5, label=r'$T_i$')
VerreSeulGraph.errorbar(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[1], xerr= 0., yerr=Yerror(VerreSeul[1]), fmt='D',c='r', capsize=5, label=r'$T_{si}$')
VerreSeulGraph.errorbar(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[2], xerr= 0., yerr=Yerror(VerreSeul[2]), fmt='+',c='g', capsize=5, label=r'$T_{e}$')
VerreSeulGraph.errorbar(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[3], xerr= 0., yerr=Yerror(VerreSeul[3]), fmt='1',c='k', capsize=5, label=r'$T_{se}$')
VerreSeulGraph.set_xlabel(f't [s]')
VerreSeulGraph.set_ylabel(f'T [K]')
VerreSeulGraph.grid(True)
VerreSeulGraph.legend()

P = 1.
d_VS = 0.004
S = 0.15**2
d_VD = 2.*d_VS
d_DV = 0.0175
d_alu = 0.003

d_CUbar = 0.0807
r_CUbar = 0.0025
d_laiton = 0.0804
r_laiton = 0.0025
d_aluBar = 0.0798
r_aluBar=0.0025
d_acier = 0.08
r_acier=0.0025

deltaP = 0.3

def tempErrorK(T_i, T_e, S_):
    return (deltaP/(T_i -T_e)  +   P*(tempError(T_i)+tempError(T_e))/((T_i -T_e)**2))/S_

def YerrorK(T_i, T_e, S_) :
    vectFuncKL = np.vectorize(tempErrorK)
    return vectFuncKL(T_i, T_e, S_)

def YerrorL(T_i, T_e, S_, d_):
    return d_*YerrorK(T_i, T_e, S_)

kappa_VS =  P/(S*(VerreSeul[0]-VerreSeul[2]))
lambda_VS = P*d_VS/(S*(VerreSeul[1]-VerreSeul[3]))
kappa_VD = P/(S*(VerreDouble[0]-VerreDouble[2]))
lambda_VD = P*d_VD/(S*(VerreDouble[1] - VerreDouble[3]))
kappa_DV = P/(S*(doubleVitrage[0] -doubleVitrage[2]))
lambda_DV = P*d_DV/(S*(doubleVitrage[1]-doubleVitrage[3]))
kappa_alu = P/(S*(aluminium[0] - aluminium[2]))
lambda_alu = P*d_alu/(S*(aluminium[1]- aluminium[3]))

kappa_CU = P/(np.pi*(r_CUbar**2) *(cuivreBar[0]-cuivreBar[1]))
lambda_CU = kappa_CU*d_CUbar
kappa_laiton = P/(np.pi*(r_laiton**2) *(laitonBar[0]-laitonBar[1]))
lambda_laiton = kappa_laiton*d_laiton
kappa_aluBar = P/(np.pi*(r_aluBar**2) *(aluminiumBar[0]-aluminiumBar[1]))
lambda_aluBar = kappa_aluBar*d_aluBar
kappa_acier = P/(np.pi*(r_acier**2) *(acierBar[0]-acierBar[1]))
lambda_acier = kappa_acier*d_acier

coef, kappaGraph = plt.subplots(constrained_layout=True)
kappaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), kappa_VS, yerr= YerrorK(VerreSeul[0], VerreSeul[2], S), capsize=5, fmt='x', label=f'Single glass pane')
kappaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), kappa_VD, yerr= YerrorK(VerreDouble[0], VerreDouble[2], S), capsize=5, fmt='x', label=f'Double glass pane')
kappaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), kappa_DV, yerr= YerrorK(doubleVitrage[0], doubleVitrage[2], S), capsize=5, fmt='x', label=f'Double glazed')
kappaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), kappa_alu, yerr=YerrorK(aluminium[0], aluminium[2], S), capsize=5, fmt='x', label=f'Al sheet')
kappaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1)[1:], kappa_CU[1:], yerr=YerrorK(cuivreBar[0], cuivreBar[1], np.pi*(r_CUbar**2))[1:], capsize=5, fmt='x', label=f'Cu rod')
kappaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), kappa_laiton, yerr=YerrorK(laitonBar[0], laitonBar[1], np.pi*(r_laiton**2)), capsize=5, fmt='x', label=f'Brass rod')
kappaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), kappa_aluBar, yerr=YerrorK(aluminiumBar[0], aluminiumBar[1], np.pi*(r_aluBar**2)), capsize=5, fmt='x', label=f'Al rod')
kappaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), kappa_acier, yerr=YerrorK(acierBar[0], acierBar[1], np.pi*(r_acier**2)), capsize=5, fmt='x', label=f'Steel rod')
kappaGraph.set_xlabel(f't [s]')
kappaGraph.set_ylabel(r'$\kappa$')
kappaGraph.grid(True)
kappaGraph.legend()

coef, lambdaGraph = plt.subplots(constrained_layout=True)
lambdaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), lambda_VS, yerr=YerrorL(VerreSeul[1], VerreSeul[3],S, d_VS), capsize=5, fmt='x', c='b', label=f'Single glass pane')
lambdaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), lambda_VD, yerr=YerrorL(VerreDouble[1], VerreDouble[3],S, d_VD), capsize=5, fmt='D', c='r', label=f'Double glass pane')
lambdaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), lambda_DV, yerr=YerrorL(doubleVitrage[1], doubleVitrage[3],S, d_DV), capsize=5, fmt='+', c='g', label=f'Double glazed')
lambdaGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), lambda_alu, yerr=YerrorL(aluminium[1], aluminium[3],S, d_alu), capsize=5, fmt='1', c='k', label=f'Al sheet')
lambdaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1)[1:], lambda_CU[1:], yerr=YerrorL(cuivreBar[0], cuivreBar[1], np.pi*(r_CUbar**2), d_CUbar)[1:], capsize=5, fmt='x', c='b', label=f'Cu rod')
lambdaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), lambda_laiton, yerr=YerrorL(laitonBar[0], laitonBar[1], np.pi*(r_laiton**2), d_laiton), capsize=5, fmt='D', c='r', label=f'Brass rod')
lambdaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), lambda_aluBar, yerr=YerrorL(aluminiumBar[0], aluminiumBar[1], np.pi*(r_aluBar**2), d_aluBar), capsize=5, fmt='+', c='g', label=f'Al rod')
lambdaGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), lambda_acier, yerr=YerrorL(acierBar[0], acierBar[1], np.pi*(r_acier**2), d_acier), capsize=5, fmt='1', c='k', label=f'Steel rod')
lambdaGraph.set_xlabel(f't [s]')
lambdaGraph.set_ylabel(r'$\mathrm{\lambda}$')



fig, doubleVitrageGraph = plt.subplots(constrained_layout=True)
doubleVitrageGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[0], xerr= 0., yerr=Yerror(doubleVitrage[0]),fmt='x', c='b', capsize=5,label=r'$T_i$')
doubleVitrageGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[1], xerr= 0., yerr=Yerror(doubleVitrage[1]),fmt='D', c='r',capsize=5,label=r'$T_{si}$')
doubleVitrageGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[2], xerr= 0., yerr=Yerror(doubleVitrage[2]),fmt='+', c='g', capsize=5,label=r'$T_{e}$')
doubleVitrageGraph.errorbar(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[3], xerr= 0., yerr=Yerror(doubleVitrage[3]),fmt='1', c='k', capsize=5,label=r'$T_{se}$')
doubleVitrageGraph.set_xlabel(f't [s]')
doubleVitrageGraph.set_ylabel(f'T [K]')
doubleVitrageGraph.grid(True)
doubleVitrageGraph.legend()

fig, aluminiumGraph= plt.subplots(constrained_layout=True)
aluminiumGraph.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[0], xerr= 0., yerr=Yerror(aluminium[0]) , fmt='x', c='b', capsize=5,label=r'$T_i$')
aluminiumGraph.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[1], xerr= 0., yerr=Yerror(aluminium[1]) , fmt='D', c='r', capsize=5,label=r'$T_{si}$')
aluminiumGraph.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[2], xerr= 0., yerr=Yerror(aluminium[2]) , fmt='+', c='g', capsize=5,label=r'$T_{e}$')
aluminiumGraph.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[3], xerr= 0., yerr=Yerror(aluminium[3]) , fmt='1', c='k', capsize=5,label=r'$T_{se}$')
aluminiumGraph.set_xlabel(f't [s]')
aluminiumGraph.set_ylabel(f'T [K]')
aluminiumGraph.grid(True)
aluminiumGraph.legend()


fig, VerreDoubleGraph= plt.subplots(constrained_layout=True)
VerreDoubleGraph.errorbar(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[0], xerr= 0., yerr=Yerror(VerreDouble[0]), fmt='x', c='b', capsize=5,label=r'$T_i$')
VerreDoubleGraph.errorbar(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[1], xerr= 0., yerr=Yerror(VerreDouble[1]), fmt='D', c='r', capsize=5,label=r'$T_{si}$')
VerreDoubleGraph.errorbar(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[2], xerr= 0., yerr=Yerror(VerreDouble[2]), fmt='+', c='g', capsize=5,label=r'$T_{e}$')
VerreDoubleGraph.errorbar(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[3], xerr= 0., yerr=Yerror(VerreDouble[3]), fmt='1', c='k', capsize=5,label=r'$T_{se}$')
VerreDoubleGraph.set_xlabel(f't [s]')
VerreDoubleGraph.set_ylabel(f'T [K]')
VerreDoubleGraph.grid(True)
VerreDoubleGraph.legend()

fig, cuivreBarGraph= plt.subplots(constrained_layout=True)
cuivreBarGraph.errorbar(30*np.arange(1, len(cuivreBar[0])+1), cuivreBar[0], xerr= 0., yerr=Yerror(cuivreBar[0]), capsize=5, fmt='x', c='b', label=r'$T_h$')
cuivreBarGraph.errorbar(30*np.arange(1, len(cuivreBar[0])+1), cuivreBar[1], xerr= 0., yerr=Yerror(cuivreBar[1]), capsize=5, fmt='1', c='r', label=r'$T_c$')
cuivreBarGraph.set_xlabel(f't [s]')
cuivreBarGraph.set_ylabel(f'T [K]')
cuivreBarGraph.grid(True)
cuivreBarGraph.legend()


fig, laitonBarGraph= plt.subplots(constrained_layout=True)
laitonBarGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), laitonBar[0], xerr= 0., yerr=Yerror(laitonBar[0]), capsize=5, fmt='x', c='b', label=r'$T_h$')
laitonBarGraph.errorbar(30*np.arange(1, len(laitonBar[0])+1), laitonBar[1], xerr= 0., yerr=Yerror(laitonBar[1]), capsize=5, fmt='1', c='r', label=r'$T_c$')
laitonBarGraph.set_xlabel(f't [s]')
laitonBarGraph.set_ylabel(f'T [K]')
laitonBarGraph.grid(True)
laitonBarGraph.legend()


fig, aluminiumBarGraph= plt.subplots(constrained_layout=True)
aluminiumBarGraph.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), aluminiumBar[0], xerr= 0. , yerr=Yerror(aluminiumBar[0]) , capsize=5, fmt='x', c='b',  label=r'$T_h$')
aluminiumBarGraph.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), aluminiumBar[1], xerr= 0. , yerr=Yerror(aluminiumBar[1]) , capsize=5, fmt='1', c='r',  label=r'$T_c$')
aluminiumBarGraph.set_xlabel(f't [s]')
aluminiumBarGraph.set_ylabel(f'T [K]')
aluminiumBarGraph.grid(True)
aluminiumBarGraph.legend()

fig, acierBarGraph= plt.subplots(constrained_layout=True)
acierBarGraph.errorbar(30*np.arange(1, len(acierBar[0])+1), acierBar[0], xerr=0., yerr=Yerror(acierBar[0]), capsize=5, fmt='x', c='b', label=r'$T_h$')
acierBarGraph.errorbar(30*np.arange(1, len(acierBar[0])+1), acierBar[1], xerr=0., yerr=Yerror(acierBar[1]), capsize=5, fmt='1', c='r', label=r'$T_c$')
acierBarGraph.set_xlabel(f't [s]')
acierBarGraph.set_ylabel(f'T [K]')
acierBarGraph.grid(True)
acierBarGraph.legend()

print((VerreSeul[0] -VerreSeul[2]).shape, (30*np.arange(1, len(aluminium[0]+1))).shape)
diff, diffPlaqueIntern = plt.subplots(constrained_layout=True)
diffPlaqueIntern.errorbar(30*np.arange(1, len(aluminium[0])+1), VerreSeul[0] -VerreSeul[2], yerr=0.1, capsize=5, fmt='x', c='b', label=f'Single glass pane')
diffPlaqueIntern.errorbar(30*np.arange(1, len(aluminium[0])+1), VerreDouble[0]-VerreDouble[2], yerr=0.1, capsize=5, fmt='D', c='r', label=f'Double glass pane')
diffPlaqueIntern.errorbar(30*np.arange(1, len(aluminium[0])+1),doubleVitrage[0]-doubleVitrage[2] , yerr=0.1, capsize=5, fmt='+', c='g', label=f'Double glazing')
diffPlaqueIntern.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[0]-aluminium[2], yerr=0.1, capsize=5, fmt='1', c='k', label=f'Aluminum')
diffPlaqueIntern.set_xlabel(f't [s]')
diffPlaqueIntern.set_ylabel(r'$\mathrm{\Delta T_{far} \, [K]}$')
diffPlaqueIntern.grid(True)
diffPlaqueIntern.legend()

diff, diffPlaqueExtern = plt.subplots(constrained_layout=True)
diffPlaqueExtern.errorbar(30*np.arange(1, len(aluminium[0])+1), VerreSeul[1]-VerreSeul[3], yerr=0.1, capsize=5, fmt='x', c='b', label=f'Single glass pane')
diffPlaqueExtern.errorbar(30*np.arange(1, len(aluminium[0])+1), VerreDouble[1]-VerreDouble[3], yerr=0.1, capsize=5, fmt='D', c='r', label=f'Double glass pane')
diffPlaqueExtern.errorbar(30*np.arange(1, len(aluminium[0])+1), doubleVitrage[1]-doubleVitrage[3], yerr=0.1, capsize=5, fmt='+', c='g', label=f'Double glazing')
diffPlaqueExtern.errorbar(30*np.arange(1, len(aluminium[0])+1), aluminium[1]-aluminium[3], yerr=0.1, capsize=5, fmt='1', c='k', label=f'Aluminum')
diffPlaqueExtern.set_xlabel(f't [s]')
diffPlaqueExtern.set_ylabel(r'$\mathrm{\Delta T_{surface} \, [K]}$')
diffPlaqueExtern.grid(True)
diffPlaqueExtern.legend()

diff, diffRods = plt.subplots(constrained_layout=True)
diffRods.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), cuivreBar[0] -cuivreBar[1] , yerr=0.1, capsize=5, fmt='x', c='b', label=f'Copper')
diffRods.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), laitonBar[0]-laitonBar[1] , yerr=0.1, capsize=5, fmt='D', c='r', label=f'Brass')
diffRods.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), aluminiumBar[0]-aluminiumBar[1], yerr=0.1, capsize=5, fmt='+', c='g', label=f'Aluminum')
diffRods.errorbar(30*np.arange(1, len(aluminiumBar[0])+1), acierBar[0]-acierBar[1], yerr=0.1, capsize=5, fmt='1', c='k', label=f'Steel')
diffRods.set_xlabel(f't [s]')
diffRods.set_ylabel(r'$\mathrm{\Delta T \, [ K]}$')
diffRods.grid(True)
diffRods.legend()

def model(x,a,b,v0):
    return a+v0 -a*np.exp(b*x)

def findFit(x_,y_):
    v0 = y_[0]
    initial_guess = [1, -0.01]
    popt, _ =  curve_fit(lambda x, a, b: model(x, a, b, v0), x_, y_, p0=initial_guess)
    return popt

longtemps = 30*np.arange(1, len(aluminium[0]) + 1)
petittemps =  30*np.arange(1, len(aluminiumBar[0]) + 1)

diffVerreSeulI = VerreSeul[0]-VerreSeul[2]
diffVerreSeulE = VerreSeul[1]-VerreSeul[3]
diffVerreDoubleI = VerreDouble[0]-VerreDouble[2]
diffVerreDoubleE = VerreDouble[1]-VerreDouble[3]
diffDoubleVitrageI = doubleVitrage[0]-doubleVitrage[2]
diffDoubleVitrageE = doubleVitrage[1]-doubleVitrage[3]
diffAluI = aluminium[0]-aluminium[2]
diffAluE = aluminium[1]-aluminium[3]
diffCu = cuivreBar[0]-cuivreBar[1]
diffAluB = aluminiumBar[0]-aluminiumBar[1]
diffLaiton = laitonBar[0]-laitonBar[1]
diffAcier = acierBar[0]-acierBar[1]

diffPlaqueIntern.plot(longtemps, model(longtemps, 10.621, -0.00103, diffVerreSeulI[0]), c='b')
diffPlaqueExtern.plot(longtemps, model(longtemps, 3.126, -0.00107, diffVerreSeulE[0]), c='b')
diffPlaqueIntern.plot(longtemps, model(longtemps, 7.161, -0.00133, diffVerreDoubleI[0]), c='r')
diffPlaqueExtern.plot(longtemps, model(longtemps, 2.802, -0.00089, diffVerreDoubleE[0]), c='r')
a,b =  findFit(longtemps, diffAluI)
print(f'AluI',a,b)
diffPlaqueIntern.plot(longtemps, model(longtemps,a,b, diffAluI[0]), c='k')
# a,b = findFit(longtemps, diffAluE)
# print(f'AluE', a,b)
# diffPlaqueExtern.plot(longtemps, model(longtemps,a,b, diffAluE[0]))
a,b = findFit(longtemps, diffDoubleVitrageI)
print(f'Double Vitrage I', a,b)
diffPlaqueIntern.plot(longtemps, model(longtemps,a,b, diffDoubleVitrageI[0]), c='g')
a,b = findFit(longtemps, diffDoubleVitrageE)
print(f'Double Vitrage E', a,b)
diffPlaqueExtern.plot(longtemps, model(longtemps,a,b, diffDoubleVitrageE[0]), c='g')
a,b = findFit(petittemps, diffCu)
print(f'Cu', a,b)
diffRods.plot(petittemps, model(petittemps,a,b,diffCu[0]), c='b')
a,b = findFit(petittemps, diffAluB)
print(f'AluB ',a,b)
diffRods.plot(petittemps, model(petittemps, a,b,diffAluB[0]), c='g')
a,b = findFit(petittemps, diffLaiton)
print(f'laiton ',a,b)
diffRods.plot(petittemps, model(petittemps, a,b,diffLaiton[0]), c='r')
a,b = findFit(petittemps, diffAcier)
print(f'Acier ',a,b)
diffRods.plot(petittemps, model(petittemps,a,b,diffAcier[0]), c='k')

#diffPlaqueIntern.plot()

"""
coeffVS = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(VerreSeul[0]-VerreSeul[2]), 1)
fitVS = np.exp(coeffVS[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffVS[1])
diffPlaqueIntern.plot(30*np.arange(1, len(aluminium[0])+1), fitVS)

coeffVD = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(VerreDouble[0]-VerreDouble[2]), 1)
fitVD = np.exp(coeffVD[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffVD[1])
diffPlaqueIntern.plot(30*np.arange(1, len(aluminium[0])+1), fitVD)

coeffDV = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(doubleVitrage[0]-doubleVitrage[2]), 1)
fitDV = np.exp(coeffDV[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffDV[1])
diffPlaqueIntern.plot(30*np.arange(1, len(aluminium[0])+1), fitDV)

coeffAl = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(aluminium[0]-aluminium[2]), 1)
fitAl = np.exp(coeffAl[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffAl[1])
diffPlaqueIntern.plot(30*np.arange(1, len(aluminium[0])+1), fitAl)

coeffVSI = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(VerreSeul[1]-VerreSeul[3]), 1)
fitVSI = np.exp(coeffVSI[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffVSI[1])
diffPlaqueExtern.plot(30*np.arange(1, len(aluminium[0])+1), fitVSI)

coeffVDI = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(VerreDouble[1]-VerreDouble[3]), 1)
fitVDI = np.exp(coeffVDI[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffVDI[1])
diffPlaqueExtern.plot(30*np.arange(1, len(aluminium[0])+1), fitVDI)

coeffAlI = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(aluminium[1]-aluminium[3]), 1)
fitAlI = np.exp(coeffAlI[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffAlI[1])
diffPlaqueExtern.plot(30*np.arange(1, len(aluminium[0])+1), fitAlI)

coeffDVI = np.polyfit(30*np.arange(1, len(aluminium[0])+1), np.log(doubleVitrage[1]-doubleVitrage[3]), 1)
fitDVI = np.exp(coeffDVI[0]*(30*np.arange(1, len(aluminium[0])+1)) + coeffDVI[1])
diffPlaqueExtern.plot(30*np.arange(1, len(aluminium[0])+1), fitDVI)

coeffLt = np.polyfit(30*np.arange(1, len(aluminiumBar[0])+1), np.log(laitonBar[0]-laitonBar[1]), 1)
fitLt = np.exp(coeffLt[0]*(30*np.arange(1, len(aluminiumBar[0])+1)) + coeffLt[1])
diffRods.plot(30*np.arange(1, len(aluminiumBar[0])+1), fitLt)

coeffAlB = np.polyfit(30*np.arange(1, len(aluminiumBar[0])+1), np.log(aluminiumBar[0]-aluminiumBar[1]), 1)
fitAlB = np.exp(coeffAlB[0]*(30*np.arange(1, len(aluminiumBar[0])+1)) + coeffAlB[1])
diffRods.plot(30*np.arange(1, len(aluminiumBar[0])+1), fitAlB)

coeffCu = np.polyfit(30*np.arange(1, len(aluminiumBar[0])+1), np.log(cuivreBar[0]-cuivreBar[1]), 1)
fitCu = np.exp(coeffCu[0]*(30*np.arange(1, len(aluminiumBar[0])+1)) + coeffCu[1])
diffRods.plot(30*np.arange(1, len(aluminiumBar[0])+1), fitCu)

coeffA = np.polyfit(30*np.arange(1, len(aluminiumBar[0])+1), np.log(acierBar[0]-acierBar[1]), 1)
fitA = np.exp(coeffA[0]*(30*np.arange(1, len(aluminiumBar[0])+1)) + coeffA[1])
diffRods.plot(30*np.arange(1, len(aluminiumBar[0])+1), fitA)
"""



plt.show()
