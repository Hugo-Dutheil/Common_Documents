import numpy as np
import scipy as sp
import sys
import matplotlib.pyplot as plt
import os

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)


def fittingFunction (t: np.array, a:float, b:float, c:float, d:float, e:float) -> np.array :
    return np.exp(-c*t + d)*np.sin(a*t + b) + e


def build_sparse_K (k : np.array(float)) -> any:
    centDiag: np.array(float) = -k - np.concatenate((k[1:], [k[0]])) #wraps up the vector by one
    return sp.sparse.diags(diagonals=(k[0],k[1:], centDiag, k[1:], k[0]), offsets=(-len(k)+1,-1,0,1, len(k)-1), format='csr')

def integrate(x:np.array, xdot:np.array, K:any, t:float, dt:float) -> tuple[np.array, np.array, float] :
    newX = x + xdot*dt + (K@x *dt**2) /2.
    newXdot = xdot + (K@x + K@newX)*dt/2.
    t += dt
    return newX, newXdot, t

def energy(x:np.array(float), xdot:np.array(float), t:float, K:any, m:np.array = None) -> tuple[float, float, float]:
    if m is None :
        m = np.ones_like(x, dtype=float)
    ener: float = 0.
    kin: float = 0.
    pot:float = 0.
    kin += np.sum(np.dot(m,xdot**2))/2. # K = 1/2 mv^2
    pot -= np.sum(x.T@K@ x)/2. # U = 1/2 <x|K|x>
    ener = kin + pot
    return kin, pot, ener

def power_method(K: any, tol: float = 1e-8, max_iter=100) -> tuple[float, np.array] :
    guess = np.ones(K.shape[0])/np.sqrt(K.shape[0])
    lam = 0
    for i in range(max_iter):
        guess = K@guess
        guess /= np.linalg.norm(guess)
        newLam = (guess.T @(K @guess))/(np.dot(guess,guess))
        if np.abs(lam- newLam) < tol :
            break
        lam = newLam
    return lam, guess


def writeFiles(x:np.array(float), t:float, nm:np.array(float), x_file: str, nm_file: str) -> None :
    #, omega:np.array(float)) ->None :
    with open(x_file, "w") as f:
        f.write(f"{t}\n")
        [f.write(f'{_x}\n') for _x in x]
    with open(nm_file, "w") as f :
        [f.write(f'{_nm}\n') for _nm in nm]


def runSimulation(tFinal, dt, x, xdot, K)->tuple[list, list, list, list, list, list, np.array] :
    t = 0
    times = []
    ener = []
    kin = []
    pot = []
    pos = []
    vel = []
    while t < tFinal-dt :
        x, xdot, t = integrate(x, xdot, K, t, dt)
        times.append(t)
        k, u, e = energy(x, xdot, t, K)
        ener.append(e)
        kin.append(k)
        pot.append(u)
        pos.append(x[0])
        vel.append(xdot[0])
    if not np.isclose(t, tFinal) :
        dt = tFinal - t
        x, xdot, t = integrate(x, xdot, K, t, dt)
    return times, pos, vel, ener, kin, pot, x



def __main__ () ->None :


# checking if the correct number of files are given and tries to open them and checks if outputs exist already
    if len(sys.argv) != 5:
        raise ValueError("Did not provide all files. Aborting")
    _, POSITION_FILE, K_FILE, TIME, STEP = sys.argv
    X_RETURN_FILE = "xt.txt"
    NM_FILE = "nm.txt"
    tFinal = float(TIME)
    dt = float(STEP)
    try :
        k = np.loadtxt(K_FILE)
        x = np.loadtxt(POSITION_FILE)
        x1 = np.loadtxt("x1_test.txt")
        F = np.loadtxt("F_test.txt")
        xEigTh = np.loadtxt("nm_test.txt")
    except :
        raise Exception("Could not find one of the files.")


    #sometimes it caused problems to create the file and immediatly write in it so I just check if I need to create the output file
    if (not os.path.isfile(X_RETURN_FILE)) :
        with open(X_RETURN_FILE, 'w') as f :
            pass
    if (not os.path.isfile(NM_FILE)) :
        with open(NM_FILE, 'w') as f :
            pass

    K = build_sparse_K(k)
    xdot: np.array = np.zeros_like(x, dtype=float)

    times, pos, vel, ener, kin, pot, finalPos = runSimulation(tFinal, dt, x, xdot, K) #runs everything
    eigVal, eigVect = power_method(K)
    xEig = eigVect
    xdot = np.zeros_like(xEig, dtype=float)

    timesNM, posNM, velNM, enerNM, kinNM, potNM, _ = runSimulation(tFinal, dt, xEig, xdot, K) #runs everything but in normal mode

    writeFiles(pos, times[-1], eigVect, X_RETURN_FILE, NM_FILE) #write out the data in the specified files

    print("Fidelities of NM vector : ", np.abs(np.dot(xEigTh, xEig))**2)
    print("Delta in energy are (not NM/ NM): ", np.max(ener)-np.min(ener), np.max(enerNM)-np.min(enerNM))

    _, energy = plt.subplots(constrained_layout=True) #plots the kinetic, potential, total energy
    energy.plot(times, ener, 'bx', label='E')
    energy.plot(times, pot, 'r3', label = 'U')
    energy.plot(times, kin, 'kD', label = 'T')
    a, b, c, d, e= sp.optimize.curve_fit(fittingFunction, times, pot)[0]
    energy.plot(times, fittingFunction(np.array(times), a, b, c, d, e), label='Dampened sinusoïdal fit for U')
    energy.set_xlabel(f't [s]')
    energy.set_ylabel(f'E [j]')
    energy.grid()
    energy.legend()

    _, pos_t = plt.subplots(constrained_layout=True) #plots the displacement of the first mass
    pos_t.plot(times, pos, 'k-x')
    pos_t.set_xlabel(f't [s]')
    pos_t.set_ylabel(r'$x_1$ [m]')
    pos_t.grid()

    _, energyNM = plt.subplots(constrained_layout=True) # same but with the normal mode as an initial condition
    energyNM.plot(timesNM, enerNM, 'b-x', label='E')
    energyNM.plot(timesNM, potNM, 'r-x', label = 'U')
    energyNM.plot(timesNM, kinNM, 'k-x', label = 'T')
    energyNM.set_xlabel(f't [s]')
    energyNM.set_ylabel(f'E [j]')
    energyNM.grid()
    energyNM.legend()

    _, pos_tNM = plt.subplots(constrained_layout=True)
    pos_tNM.plot(timesNM, posNM, 'k-x')
    pos_tNM.set_xlabel(f't [s]')
    pos_tNM.set_ylabel(r'$x_1$ [m]')
    pos_tNM.grid()
    plt.show()

__main__()
