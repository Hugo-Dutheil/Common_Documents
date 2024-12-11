import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)


#---------PARTIE 1 : BALAYAGE V/I------------
#PARTIEI 1.A

#       0   0.1  0.2 ... 1
#20KV
#25
#30
#35

Imp = np.array([
    [8., 290., 530., 775., 1000., 1190., 1400., 1580., 1740., 1900., 2030.],
    [1., 860., 1560., 2180., 2730., 3270., 3710., 4080., 4470., 4720., 4940.],
    [0., 1740., 3050., 4050., 4850., 5340., 5690., 5880., 5990., 6010., 6010.],
    [1., 2760., 4430., 5410., 5880., 6020., 5970., 5750., 5460., 5130., 4780.],
])

rangeA = np.arange(0,11)*0.1
print(len(rangeA), len(Imp[0,:]), len(Imp[:,0]))
fig, ImpA = plt.subplots(constrained_layout = True)
ImpA.plot(rangeA, Imp[0,:], marker='x', c='b', label=f'20 [kV]')
ImpA.plot(rangeA, Imp[1,:], marker='D', c='r', label=f'25 [kV]')
ImpA.plot(rangeA, Imp[2,:], marker='+', c='g', label=f'30 [kV]')
ImpA.plot(rangeA, Imp[3,:], marker='1', c='k', label=f'35 [kV]')
ImpA.set_xlabel(f'I [mA]')
ImpA.set_ylabel(f'response [1/s]')
ImpA.grid(True)
ImpA.legend(loc='upper left',fontsize=15)


#PARTIE 1.B (A TENSION FIXE)
I1_b = np.arange(0,11)*0.01 # I dans [0 à 0.1 step = 0.01]
print(I1_b)
coeff1 = np.array([50., 230., 430., 640., 980., 1170., 1310., 1480., 1620., 1800., 1940.]) #pour les 3 premiers de la partie 4 (30 kV)
coeff2 = np.array([90., 450., 810., 1100., 1420., 1690., 1980., 2200., 2480., 2740., 2980.]) #pour les derniers de la partie 4 (35 kV)

fitCoeff1 = np.polyfit(I1_b, coeff1, 1)
fitCoeff2 = np.polyfit(I1_b, coeff2, 1)

print(f'Les coefficients de fit sont : ', fitCoeff1, f' et ', fitCoeff2)

fig, Imp1_b = plt.subplots(constrained_layout = True)
Imp1_b.scatter(I1_b, coeff1, marker='x', c='b', label=f'30 [kV]')
Imp1_b.scatter(I1_b, coeff2, marker='D', c='r', label=f'35 [kV]')
Imp1_b.plot(I1_b, fitCoeff1[0]*I1_b + fitCoeff1[1])
Imp1_b.plot(I1_b, fitCoeff2[0]*I1_b + fitCoeff2[1])
Imp1_b.set_xlabel(f'I [mA]')
Imp1_b.set_ylabel(f'response [1/s]')
Imp1_b.grid(True)
Imp1_b.legend()

#----------PARTIE 2 (DIFFRACTION CRISTALLINE AVEC NaCl)-------------

#cristal = NaCl
# V dans [20, 25, 30, 35] kV
I = 0.001

data2_20 = pd.read_csv(f'groupe66_20kV.csv')
rep2_20 = data2_20['response']
data2_25 = pd.read_csv(f'groupe66_25kV.csv')
rep2_25 = data2_25['response']
data2_30 = pd.read_csv(f'groupe66_30kV.csv')
rep2_30 = data2_30['response']
data2_35 = pd.read_csv(f'groupe66_35kV.csv')
rep2_35 = data2_35['response']

inclinaison2_20 = 0.1*np.arange(0,len(rep2_20))
inclinaison2_25 = 0.1*np.arange(0,len(rep2_25))
inclinaison2_30 = 0.1*np.arange(0,len(rep2_30))
inclinaison2_35 = 0.1*np.arange(0,len(rep2_35))

fig2, rep2 = plt.subplots(constrained_layout=True)
rep2.plot(inclinaison2_20, rep2_20, c='b', label=f'20 [kV]')
rep2.plot(inclinaison2_25, rep2_25, c='r', label=f'25 [kV]')
rep2.plot(inclinaison2_30, rep2_30, c='g', label=f'30 [kV]')
rep2.plot(inclinaison2_35, rep2_35, c='k', label=f'35 [kV]')
rep2.set_xlabel(f'Angle [°]')
rep2.set_ylabel(f'response [1/s]')
rep2.grid(True)
rep2.legend()

#---------PARTIE 3 (FILTRE EN ALU)-------------
V3 = 30000. #(30 kV)
I3 = 0.00005 #(0.05 mA)

data3 = pd.read_csv(f'groupe66_alu.csv')
rep3 = data3['response']

inclinaison3 = 0.1*np.arange(0,len(rep3))

fig3, GrapheRep3 = plt.subplots(constrained_layout=True)
GrapheRep3.plot(inclinaison3, rep3)
GrapheRep3.set_xlabel(f'Angle [°]')
GrapheRep3.set_ylabel(f'response [1/s]')
GrapheRep3.grid(True)

pallier = [np.mean(rep3[22:63]), np.mean(rep3[119:159]), np.mean(rep3[218:260]), np.mean(rep3[316:360]), np.mean(rep3[415:454]), np.mean(rep3[513:556]), np.mean(rep3[614:652])]

coeffPallier = np.polyfit(np.arange(0,7), -np.log(pallier/pallier[0]), 1)
print("Les coefficients pour l'alu sont de : ", coeffPallier)
fig3, evoRep3 = plt.subplots(constrained_layout=True)
evoRep3.scatter(np.arange(0, 7), -np.log(pallier/pallier[0]), marker = 'x')
evoRep3.plot(np.arange(0,7), coeffPallier[0]*np.arange(0,7)+coeffPallier[1])
evoRep3.set_xlabel(f'l [mm]')
evoRep3.set_ylabel(r'$\mathrm{- ln\left(\frac{R}{R_0}\right)}$')
evoRep3.grid(True)

#----------PARTIE 4 (NOMBRE ATOMIQUE VARIABLE)--------------

#pour les 3 premiers
V4_1 = 30000. #(30 kV)
I4_1 = 0.00005 #(0.05 mA)

data4_1 = pd.read_csv(f'groupe66_3premier.csv')
rep4_1 = data4_1['response']

inclinaison4_1 = 0.1*np.arange(0, len(rep4_1))

fig4, rep4 = plt.subplots(constrained_layout=True)
rep4.plot(inclinaison4_1, rep4_1, c='b',label=f'30 [kV], 0.05 [mA]')

#pour les derniers

V4_2 = 35000. #(35 kV)
I4_2 = 0.001 #(1 mA)

data4_2 = pd.read_csv(f'groupe66_dernier_max.csv')
rep4_2 = data4_2['response']

inclinaison4_2 = 0.1*np.arange(0, len(rep4_2)) + inclinaison4_1[-1]

rep4.plot(inclinaison4_2, rep4_2, c='r', label=f'35 [kV], 1 [mA]')

#Les palliers :
pallier4_1 = np.array([np.mean(rep4_1[23:62]), np.mean(rep4_1[120:158]), np.mean(rep4_1[220:254])])
pallier4_2 = np.array([np.mean(rep4_2[28:69]), np.mean(rep4_2[121:166]), np.mean(rep4_2[219:265]), np.mean(rep4_2[313:364])])
print(pallier4_1, pallier4_2)
print(-2.*np.log(pallier4_1/pallier4_1[0]), -2.*np.log(pallier4_2/4780.))

rep4.set_xlabel(f'Angle [°]')
rep4.set_ylabel(f'response [1/s]')
rep4.grid(True)
rep4.legend()

#----------PARTIE 5 (DIFFRACTION CRISTALLINE AVEC LiF)-------------

# cristal = LiF
V5 = 35000. #(35 kV)
I5 = 0.001 #(1 mA)

data5 = pd.read_csv(f'groupe66_LiF.csv')
rep5_ = data5['response']

inclinaison5 = 0.1*np.arange(0,len(rep5_))

fig5, rep5 = plt.subplots(constrained_layout=True)
rep5.plot(inclinaison5, rep5_)
rep5.set_xlabel(f'Angle [°]')
rep5.set_ylabel(f'response [1/s]')
rep5.grid(True)

#---------PARTIE 6 [OPTIONNEL](FILTRE EN Cu + DIFFUSEUR Al)-----------

DeltaT = 600.
V6 = 35000. #(35 kV)
I6 = 0.001 #(1 mA)

R1 = 3.776 #[1/s]  Filtre sur émetteur
R2 = 3.096 #[1/s]   Filtre sur capteur

plt.show()
