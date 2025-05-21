# Exercise 1, Dm2, ACP - Hugo Dutheil

import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import Boltzmann

L: int = 10# lattice size is LxL
grid: np.ndarray = np.zeros(dtype=int, shape=(L,L))


def at_or (config: np.ndarray, i: int, j: int) -> int : # This just allows me to check if an index is out of range or not
    try :
        return config[i,j]
    except IndexError :
        return 0            # I choose to return 0 if it's out of range because it just works out for the problem given even though I should probably return a None type or something like that

def countNeighbors(config: np.ndarray, i: int, j: int) -> int :
    return (at_or(config, i+1, j) + at_or(config,i-1, j) + at_or(config,i, j+1) + at_or(config,i, j-1))    

def energy(config: np.ndarray) -> float :
    ener=0
    for i in range(config.shape[0]) :
        for j in range(config.shape[1]) :
            if config[i,j] == 1 :
                ener += countNeighbors(config, i, j) #I know I could just multiply every cell by every neighbor and it would give the same result but I figured this would be a bit faster, especially for large grids
    print(ener)
    return ener

def initial_random(L: int) -> np.ndarray :
    N = int(L**2 // 2)
    lineGrid = np.array([1]*N + [0]*N )#I want to create a half and half array that I reshape after a shuffle
    np.array(np.random.shuffle(lineGrid))
    return lineGrid.reshape(L,L)

def propose_move(config: np.ndarray) -> tuple[int, int, int, int] : 

    firstChoice = np.random.randint(low = 0, high=config.shape[0]*config.shape[1]-1, size= 1)
    i: int = firstChoice//config.shape[0] # This should change a 1D coordinate into a 2D one from spaces that have same dimentions (integer division to get the row and modulo to get the column)
    j: int = firstChoice%config.shape[0]
    while True :
        secondChoice = np.random.randint(low = 0, high=config.shape[0]*config.shape[1]-1, size= 1)
        i2 = secondChoice//config.shape[0]
        j2 = secondChoice%config.shape[0]
        if config[i2,j2] != config[i,j] : # This checks that I'm not selecting twice a particle or twice a hole
            break;                        # This entirely banks on the fact that a 50/50 chance of not landing on twice a particle/hole shouldn't take too long at random and that it's probably not worth seperating than choosing from each, but it also makes the run time slighlty more random, although the expected number of choices I need to make is E = Sum_n (n * (1/2)^n) = 2
    if config[i,j] == 1 :
        return i,j,i2,j2
    return i2,j2,i,j        # returns the particle then the hole

def delta_energy(config: np.ndarray, i1: int, j1: int, i2: int, j2: int) -> float :
    return .001 * (2.*countNeighbors(config, i2, j2) - 2.*countNeighbors(config, i1, j1)) # doubled since not only does the particle lose/gains the energy, but the direct neighbors aswell

def accept_move ( delta_E : float , beta : float ) -> bool :
    prob: float = np.exp(-beta*delta_E)
    print('proba = ', prob, delta_E, beta, delta_E*beta)
    return delta_E < 0. or bool(np.random.choice([1,0], size=1, p=np.array([prob, 1.-prob]).flatten()))

def structure_factor ( config : np . ndarray ) -> float :
    return np.abs(np.sum([[config[i,j] * (-1)**(i+j) for i in range(config.shape[0])] for j in range(config.shape[1])], axis=(0,1)))**2 / np.sum(config.flatten())**2

def metropolis_sweep ( config : np.ndarray , beta : float ) -> tuple [ np.ndarray , float ]:
    L2 = config.shape[0]**2
    acceptanceCounter = 0
    for _ in range(L2) :
        i1,j1, i2, j2 = propose_move(config)
        if accept_move(delta_energy(config, i1, j1, i2,j2), beta) :
            acceptanceCounter += 1
            config[i1,j1] = 0
            config[i2,j2] = 1
    return config, (acceptanceCounter/L2)



if __name__ == '__main__' :
    
    V = 1
    L = 10
    rho = .5
    T = None 
    if T == None :
        T = np.linspace(0.4, 1, 2)
    nsimul: int =  10

    beta = 1./(Boltzmann*T)
    config = initial_random(L)
    print(config)
    ener = np.zeros(dtype = float, shape=(beta.size, nsimul))
    Structfact = np.zeros(dtype = float, shape=(beta.size,nsimul))
    for i in range(beta.size) :
        for _ in range(10) :
            metropolis_sweep(config, beta[i])
        for j in range(nsimul) :
            metropolis_sweep(config, beta[i])
            ener[i,j] = energy(config)
            Structfact[i,j] = structure_factor(config)
    print(ener)
    _, struct_Temp = plt.subplots(constrained_layout=True)
    struct_Temp.scatter(T, np.mean(Structfact, axis=1))
    struct_Temp.set_xlabel(r'T [K]')
    struct_Temp.set_ylabel(r'$\mathrm{S(\pi,\pi)}$')

    _, ener_Temp = plt.subplots(constrained_layout=True)
    ener_Temp.scatter(T, np.mean(ener, axis=1))
    ener_Temp.set_xlabel(r'T [K]')
    ener_Temp.set_ylabel(r'E [J]')

    print(Boltzmann)

    plt.show()
