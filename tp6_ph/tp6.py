import numpy as np
import matplotlib.pyplot as plt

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

#PARTIE 1.B (A TENSION FIXE)
# I dans [0 à 0.1 step = 0.01]
coeff1 = np.array([50., 230., 430., 640., 980., 1170., 1310., 1480., 1620., 1800., 1940.]) #pour les 3 premiers de la partie 4 (30 kV)
coeff2 = np.array([90., 450., 810., 1100., 1420., 1690., 1980., 2200., 2480., 2740., 2980.]) #pour les derniers de la partie 4 (35 kV)


#----------PARTIE 2 (DIFFRACTION CRISTALLINE AVEC NaCl)-------------

#cristal = NaCl
# V dans [20, 25, 30, 35] kV
I = 0.001

#---------PARTIE 3 (FILTRE EN ALU)-------------
V3 = 30000. #(30 kV)
I3 = 0.00005 #(0.05 mA)

#----------PARTIE 4 (NOMBRE ATOMIQUE VARIABLE)--------------

#pour les 3 premiers
V4_1 = 30000. #(30 kV)
I4_1 = 0.00005 #(0.05 mA)

#pour les derniers

V4_2 = 35000. #(35 kV)
I4_2 = 0.001 #(1 mA)

#read csv file

#----------PARTIE 5 (DIFFRACTION CRISTALLINE AVEC LiF)-------------

# cristal = LiF
V5 = 35000. #(35 kV)
I5 = 0.001 #(1 mA)


#---------PARTIE 6 [OPTIONNEL](FILTRE EN Cu + DIFFUSEUR Al)-----------

DeltaT = 600.
V6 = 35000. #(35 kV)
I6 = 0.001 #(1 mA)

R1 = 3.776 #[Hz]  Filtre sur émetteur
R2 = 3.096 #[Hz]   Filtre sur capteur

#-----------GRAPHES--------------
rangeA = np.arange(0,11)*0.1
print(len(rangeA), len(Imp[0,:]), len(Imp[:,0]))
fig, ImpA = plt.subplots(constrained_layout = True)
for i in range(4) :
    ImpA.scatter(rangeA, Imp[i,:], marker='x')
ImpA.set_xlabel(f'I [mA]')
ImpA.set_ylabel(f'response [Hz]')
ImpA.grid(True)


plt.show()
