import numpy as np
import matplotlib.pyplot as plt

VerreSeul = [
    [22.6, 22.6, 22.7,23.1,23.5,23.8,24.2,24.5,25.,25.2,25.6,25.9,26.2,26.5,26.7,26.9,27.2,27.4,27.7,27.9,28.2,28.3,28.6,28.8,28.9,29.2,29.3,29.6,29.7,29.8,29.9,30.2,30.3,30.4,30.5,30.6,30.9,31.,31.1,31.2,31.3],
    [22.,22.,22.1,22.2,22.5,22.6,22.7,22.9,23.1,23.3,23.4,23.6,23.7,24.,24.1,24.2,24.4,24.6,24.7,24.8,25.1,25.2,25.3,25.4,25.5,25.8,25.9,26.,26.1,26.2,26.3,26.5,26.6,26.7,26.7,26.9,26.9,27.1,27.2,27.3,27.4],
    [21.5,21.5,21.5,21.5, 21.5,21.6,21.6,21.6,21.6,21.6,21.7,21.7,21.7,21.9,21.9,21.9,21.9,22.,22.,22., 22.1,22.1,22.1,22.1,22.2,22.2,22.3,22.3,22.3,22.4,22.4,22.4,22.6,22.6,22.6,22.7,22.7,22.7,22.8,22.8,22.8],
    [21.8,21.8,21.8,21.8,21.9,21.9,22.,22.,22.2,22.3,22.3,22.4,22.5,22.6,22.7,22.8,22.8,23.231,23.2,23.3,23.4,23.5,23.6,23.6,23.7,23.8,23.9,23.9,24.1,24.2,24.3,24.3,24.3,24.4,24.4,24.6,24.7,24.7,24.8,24.8,24.9]
]
print(len(VerreSeul[0]), len(VerreSeul[1]), len(VerreSeul[2]), len(VerreSeul[3]))

VerreDouble = [
    [25.8,25.8,25.9,26.3,26.6,26.9,27.3,27.7,27.9,28.2,28.6,28.7,28.9,29.3,29.4,29.7,29.8,30.1,30.2,30.4,30.5,30.8,30.9,31.1,31.2,31.3,31.4,31.5,31.7,31.8,31.9,32.,32.,32.1,32.3,32.4,32.5,32.6,32.6,32.7,32.8],
    [24.6,24.6,24.6,24.6,24.7,24.8,24.9,25.1,25.2,25.3,25,425.5,25.6,25.8,25.9,25.9,26.,26.1,26.2,26.3,26.4,26.6,26.6,26.7,26.8,26.9,26.9,27.1,27.2,27.2,27.3,27.4,27.4,27.5,27.5,27.6,27.6,27.7,27.8,27.9,27.9],
    [22.1,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.3,22.6,22.6,22.7,22.7,22.8,22.8,22.8,22.8,22.9,22.9,23.1,23.1,23.1,23.1,23.1,23.2,23.2,23.2,23.2,23.2,23.3,23.3,23.3,23.3,23.4,23.4,23.4,23.4],
    [23.7,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.9,23.9,24.1,24.1,24.1,24.2,24.2,24.2,24.2,24.4,24.5,24.5,24.6,24.6,24.6,24.6,24.7,24.7,24.7, 24.8,24.8,25.,25.,25.,25.,25.2,25.2,25.3,25.3]
]

print(len(VerreDouble[0]), len(VerreDouble[1]), len(VerreDouble[2]), len(VerreDouble[3]))
print(np.shape(VerreDouble))
doubleVitrage = [
    [26.5,26.9,27.1,27.4, 27.7,28.,28.3,28.7,28.9,29.1,29.4,29.7,29.8,30.,30.2,30.3,30.6,30.7,31.,31.1,31.2,31.3,31.4,31.7,31.8,31.9,32.1,32.2,32.3,32.4,32.6,32.7,32.8,32.9,32.9,33.,33.1,33.3,33.4,33.4,33.5],
    [24.1,24.2,24.3,24.6,24.8,24.9,25.1,25.3,25.6,25.7,25.8,26.,26.3,26.4,26.6,26.7,26.8,27.1,27.2,27.3,27.6,27.7,27.8,27.8,28.1,28.2,28.3,28.4,28.6,28.7,28.8,28.9,28.9,29.1,29.2,29.3,29.4,29.5,29.5,29.6,29.7],
    [22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,23.,23.,23.,23.,23.,23.,23.,23.,23.1,23.1,23.1],
    [22.9,22.9,22.9,22.9,22.9,22.9,22.9,22.9,23.,23.,23.,23.,23.,23.1,23.1,23.1,23.1,23.2,23.2,23.2,23.2,23.3,23.3,23.3,23.4,23.4,23.4,23.6,23.6,23.6,23.7,23.7,23.8,23.8,23.8,23.8,23.8,23.8,23.8,23.9,23.9]
]

print(len(doubleVitrage[0]), len(doubleVitrage[1]), len(doubleVitrage[2]), len(doubleVitrage[3]))
print(np.shape(doubleVitrage))
aluminium = [
    [27.5,27.8,28.,28.4,28.8, 29.2,29.5,29.9,30.2,30.4,30.8,31.,31.2,31.5,31.7,31.8,32.1,32.3,32.4,32.7,32.8,32.9,33.2,33.3,33.4,33.6,33.7,33.8,33.9,34.,34.2,34.3,34.4,34.5,34.6,34.8,34.9,34.9,35.,35.2,35.3],
    [27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.2,27.4,27.4,27.4,27.5,27.5,27.5,27.6,27.6,27.7,27.7,27.8,27.8,27.9,27.9,27.9,28.1,28.1,28.2,28.2,28.2,28.3,28.3,28.4,28.4,28.4,28.6,28.6,28.7,28.7],
    [24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.2,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.3,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.4,24.6,24.6,24.6,24.6,24.6,24.6,24.6,24.6],
    [27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.,27.1,27.1,27.1,27.1,27.2,27.2,27.4,27.4,27.4,27.5,27.5,27.5,27.6,27.6,27.7,27.7,27.7,27.8,27.8,27.9,27.9,27.9,28.1,28.1,28.1,28.2,28.2,28.2]
]
print(np.shape(aluminium))

# Sous vide

cuivreBar = [
    [22.6,22.6,22.,21.5,21.2,21.,21.,20.7,20.6,20.6,20.6,20.7,20.8,20.9,21.1,21.1,21.2,21.3,21.4,21.6,21.7],
    [22.4,19.9,17.6,15.7,14.4,13.7,13.1,12.4,12.1,11.8,11.7,11.6,11.3,11.3,11.3,11.3,11.3,11.3,11.4,11.4,11.6]
]
print(np.shape(cuivreBar))
laitonBar = [
    [24.2,24.6,24.8,25.1,25.6,26.,26.4,26.8,27.2,27.6,27.9,28.3,28.7,29.1,29.4,29.9,30.4,30.8,31.2,31.6,31.8],
    [22.7,19.3,17.5,15.4,13.9,13.,12.1,11.7,11.3,11.1,10.7,10.4,10.3,10.2,10.2,10.2,10.3,10.4,10.6,10.8,10.9]
]
print(np.shape(laitonBar))
aluminiumBar = [
    [26.1,26.1,26.1,25.9,26.1,26.2,26.5,26.8,27.,27.3,27.5,27.9,28.1,28.3,28.4,28.6,28.8,29.1,29.3,29.7,29.9],
    [23.1,21.7,19.9,18.2,17.2,16.4,16.1,15.8,15.7,15.7,15.7,15.9,15.8,15.3,14.9,14.7,14.6,14.4,14.4,14.7,15.1]
]
print(np.shape(aluminiumBar))
acierBar = [
    [29.1,29.1,29.3,29.9,30.7, 31.4, 32.1, 32.8, 32.6, 34.1, 34.6, 35.2, 35.8, 36.3, 36.9, 37.4, 38., 38.5, 39.2, 39.6, 40.1],
    [23.6,22.8,20.6,18.3,16.7, 15.5, 14.4, 13.5, 13., 12.4, 11.7, 11.2, 10.7, 10.4, 10.2, 10.1, 9.9, 9.9, 9.9, 9.9, 10.1]
]
print(np.shape(acierBar))

fig, VerreSeulGraph = plt.subplots(constrained_layout=True)
VerreSeulGraph.scatter(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[0], label=f'T1', s=10)
VerreSeulGraph.scatter(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[1], label=f'T2', s=10)
VerreSeulGraph.scatter(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[2], label=f'T3', s=10)
VerreSeulGraph.scatter(30*np.arange(1, len(VerreSeul[0])+1), VerreSeul[3], label=f'T4', s=10)
VerreSeulGraph.set_xlabel(f't [s]')
VerreSeulGraph.set_ylabel(f'T [K]')
VerreSeulGraph.grid(True)
VerreSeulGraph.legend()

fig, doubleVitrageGraph = plt.subplots(constrained_layout=True)
doubleVitrageGraph.scatter(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[0], label=f'T1', s=10)
doubleVitrageGraph.scatter(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[1], label=f'T2', s=10)
doubleVitrageGraph.scatter(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[2], label=f'T3', s=10)
doubleVitrageGraph.scatter(30*np.arange(1, len(doubleVitrage[0])+1), doubleVitrage[3], label=f'T4', s=10)
doubleVitrageGraph.set_xlabel(f't [s]')
doubleVitrageGraph.set_ylabel(f'T [K]')
doubleVitrageGraph.grid(True)
doubleVitrageGraph.legend()

fig, aluminiumGraph= plt.subplots(constrained_layout=True)
aluminiumGraph.scatter(30*np.arange(1, len(aluminium[0])+1), aluminium[0], label=f'T1', s=10)
aluminiumGraph.scatter(30*np.arange(1, len(aluminium[0])+1), aluminium[1], label=f'T2', s=10)
aluminiumGraph.scatter(30*np.arange(1, len(aluminium[0])+1), aluminium[2], label=f'T3', s=10)
aluminiumGraph.scatter(30*np.arange(1, len(aluminium[0])+1), aluminium[3], label=f'T4', s=10)
aluminiumGraph.set_xlabel(f't [s]')
aluminiumGraph.set_ylabel(f'T [K]')
aluminiumGraph.grid(True)
aluminiumGraph.legend()


fig, VerreDoubleGraph= plt.subplots(constrained_layout=True)
VerreDoubleGraph.scatter(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[0], label=f'T1', s=10)
VerreDoubleGraph.scatter(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[1], label=f'T2', s=10)
VerreDoubleGraph.scatter(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[2], label=f'T3', s=10)
VerreDoubleGraph.scatter(30*np.arange(1, len(VerreDouble[0])+1), VerreDouble[3], label=f'T4', s=10)
VerreDoubleGraph.set_xlabel(f't [s]')
VerreDoubleGraph.set_ylabel(f'T [K]')
VerreDoubleGraph.grid(True)
VerreDoubleGraph.legend()

fig, cuivreBarGraph= plt.subplots(constrained_layout=True)
cuivreBarGraph.scatter(30*np.arange(1, len(cuivreBar[0])+1), cuivreBar[0], label=f'T1', s=10)
cuivreBarGraph.scatter(30*np.arange(1, len(cuivreBar[0])+1), cuivreBar[1], label=f'T2', s=10)
cuivreBarGraph.set_xlabel(f't [s]')
cuivreBarGraph.set_ylabel(f'T [K]')
cuivreBarGraph.grid(True)
cuivreBarGraph.legend()

fig, laitonBarGraph= plt.subplots(constrained_layout=True)
laitonBarGraph.scatter(30*np.arange(1, len(laitonBar[0])+1), laitonBar[0], label=f'T1', s=10)
laitonBarGraph.scatter(30*np.arange(1, len(laitonBar[0])+1), laitonBar[1], label=f'T2', s=10)
laitonBarGraph.set_xlabel(f't [s]')
laitonBarGraph.set_ylabel(f'T [K]')
laitonBarGraph.grid(True)
laitonBarGraph.legend()


fig, aluminiumBarGraph= plt.subplots(constrained_layout=True)
aluminiumBarGraph.scatter(30*np.arange(1, len(aluminiumBar[0])+1), aluminiumBar[0], label=f'T1', s=10)
aluminiumBarGraph.scatter(30*np.arange(1, len(aluminiumBar[0])+1), aluminiumBar[1], label=f'T2', s=10)
aluminiumBarGraph.set_xlabel(f't [s]')
aluminiumBarGraph.set_ylabel(f'T [K]')
aluminiumBarGraph.grid(True)
aluminiumBarGraph.legend()

fig, acierBarGraph= plt.subplots(constrained_layout=True)
acierBarGraph.scatter(30*np.arange(1, len(acierBar[0])+1), acierBar[0], label=f'T1', s=10)
acierBarGraph.scatter(30*np.arange(1, len(acierBar[0])+1), acierBar[1], label=f'T2', s=10)
acierBarGraph.set_xlabel(f't [s]')
acierBarGraph.set_ylabel(f'T [K]')
acierBarGraph.grid(True)
acierBarGraph.legend()

plt.show()
