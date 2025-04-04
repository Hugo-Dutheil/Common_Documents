import numpy as np
import scipy as sp
import sys
import matplotlib.pyplot as plt

def build_sparse_K (k : np.array(float)) -> any:
    centDiag: np.array(float) = -k - np.concatenate((k[1:], [k[0]]))
    return sp.sparse.diags(diagonals=(k[0],k[1:], centDiag, k[1:], k[0]), offsets=(-len(k)+1,-1,0,1, len(k)-1), format='csr')

# def build_sparse_K (k : np.array(float)) -> any:
#     centDiag: np.array(float) = -k - np.roll(k, -1)
#     return sp.sparse.diags(diagonals=(k[:-1], centDiag, np.roll(k,-1)[0:]), offsets=(-1,0,1), format='csr')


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
    kin += np.sum(np.dot(m,xdot**2))/2.
    pot -= np.sum(x.T@K@ x)/2.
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
    print("Writing...")
    with open(x_file, "w") as f:
        f.write(f"{t}\n")
        [f.write(f'{_x}\n') for _x in x]
    with open(nm_file, "w") as f :
        [f.write(f'{_nm}\n') for _nm in nm]

###########################
## EXTRACT AND INTEGRATE ##
###########################

def runSimulation(tFinal, dt, x, xdot, K)->tuple[list, list, list, list, list, list] :
    t = 0
    times = []
    ener = []
    kin = []
    pot = []
    pos = []
    vel = []
    while t < tFinal-dt :
    #     print(t)
    #     print(x)
        x, xdot, t = integrate(x, xdot, K, t, dt)
        times.append(t)
        k, u, e = energy(x, xdot, t, K)
        ener.append(e)
        kin.append(k)
        pot.append(u)
        pos.append(x[0])
        vel.append(xdot[0])
    if not np.isclose(t, tFinal) :
        print("End step used.")
        dt = tFinal - t
        x, xdot, t = integrate(x, xdot, K, t, dt)
    return times, pos, vel, ener, kin, pot
###########################
####### N. Modes ##########
###########################



###########################
########## PLOT ###########
###########################
def __main__ () ->None :

    print('HERE', sys.argv)
    if len(sys.argv) != 7:
        raise Exception("Did not provide all files. Aborting")
    _, POSITION_FILE, K_FILE, TIME, STEP, X_RETURN_FILE, NM_FILE = sys.argv
    tFinal = float(TIME)
    dt = float(STEP)
    try :
        k = np.loadtxt(K_FILE)
        x = np.loadtxt(POSITION_FILE)
    except :
        raise Exception("Could not find one of the files.")

    K = build_sparse_K(k)
    xdot: np.array = np.zeros_like(x, dtype=float)

    print(f'F = ', K@x)
    print(K.todense())

    times, pos, vel, ener, kin, pot = runSimulation(tFinal, dt, x, xdot, K)
    print(ener)


    eigVal, eigVect = power_method(K)
    x = eigVect
    xdot = np.zeros_like(x, dtype=float)

    timesNM, posNM, velNM, enerNM, kinNM, potNM = runSimulation(tFinal, dt, x, xdot, K)

    writeFiles(pos, times[-1], eigVect, X_RETURN_FILE, NM_FILE)



    _, energy = plt.subplots(constrained_layout=True)
    energy.plot(times, ener, 'b-x', label='E')
    energy.plot(times, pot, 'r-x', label = 'U')
    energy.plot(times, kin, 'k-x', label = 'T')
    energy.set_xlabel(f't [s]')
    energy.set_ylabel(f'E [j]')
    energy.grid()
    energy.legend()

    _, pos_t = plt.subplots(constrained_layout=True)
    pos_t.plot(times, pos, 'k-x')
    pos_t.set_xlabel(f't [s]')
    pos_t.set_ylabel(r'$x_1$ [m]')
    pos_t.grid()

    _, energyNM = plt.subplots(constrained_layout=True)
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
