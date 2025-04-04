from matplotlib.image import GAUSSIAN
import numpy as np
import scipy as sp
import matplotlib.pyplot as plt

def build_hamiltonian(e: np.array, t: float) -> any:
    N = len(e)
    return sp.sparse.diags(diagonals = (([-t]*(N-1)), e, [-t]*(N-1)), offsets=(-1,0,1), format='csr')


def shiftedPower(H: np.ndarray, e: np.array, t: float, tol: float = 1e-10, max_iter=10000) -> tuple[float, np.array] :
    n = H.shape[0]
    guess = np.random.rand(n)
    prevGuess = guess
    lam = 0
    mu = np.min(e)-2.*t
    H_shifted = (H - sp.sparse.diags([mu]*n, offsets=0, format='csr'))
    for i in range(max_iter):
        guess = H_shifted@guess
        guess /= np.linalg.norm(guess)
        newLam = (guess.T @(H_shifted @guess))/(np.dot(guess,guess))
        # if np.abs(lam- newLam) < tol :
        if np.linalg.norm(guess-prevGuess) < tol :
            lam = newLam
            break
        lam = newLam
        prevGuess = guess
    return lam+mu, guess

def findIPR (psy: np.array) -> float :
    return np.sum((psy)**4)

def computeIPRofEV (H: np.ndarray, e: np.array, t: float, tol: float = 1e8, max_iter = 10000) -> float :
    _, eigVect = shiftedPower(H, e, t, tol, max_iter)
    return findIPR(eigVect)

def createRealizations (L: int, W: float, M: int, t: float) -> tuple[np.array, list] :
    loci = np.random.uniform(-W/2, W/2, (M, L))
    IPRs = []
    ener = []
    for locus in loci :
        H = build_hamiltonian(locus, t)
        IPRs.append(computeIPRofEV(H, locus, t))
        ener.append(energy(H, locus))
    return np.array(IPRs), ener

def energy (H: np.ndarray, v: np.array) -> float:
    return v.T@(H@v)

def __main__ () -> None :
    t: float = 1.
    e = np.loadtxt("ei_test.txt")
    eig = np.loadtxt("eigvect_test.txt")
    eig = eig.flatten()
    H = build_hamiltonian(e, t)

    eigValMax, eigVectMax = shiftedPower(H, e, t)
    print(f'eigvect = ',eigVectMax)
    print(eigValMax)
    psy: np.array = np.random.uniform(-1., 1., 100)
    H = build_hamiltonian(psy, t)
    eigVal_max, eigVect_max = sp.sparse.linalg.eigsh(H, k=1, which='LA')
    print('val = ', eigVal_max)
    print(eigVect_max/np.linalg.norm(eigVect_max))
    print(H@eig/eig)
    print(f'the IPR of psy is ', findIPR(psy))
    print(f'fidelity = ', np.linalg.norm(np.dot(eig,eigVectMax)))
    print(computeIPRofEV(H,e,t))

    IPRs, ener = createRealizations(100, 2,  5000, t)

    IPR_var = []
    Ws = [.5, 1., 2., 4., 6.]
    [IPR_var.append(createRealizations(100, W, 5000, t)[0]) for W in Ws]
    IPR_var = np.array(IPR_var)
    IPR_varMean = np.apply_along_axis(np.mean, arr=IPR_var, axis=1)
    print(IPR_varMean.shape,IPR_var.shape )
    IPR_varVar = np.array([np.sum((IPR_var[i,:]-IPR_varMean[i])**2)/len(IPR_var[i,:]) for i in range(len(Ws)) ])

    _, IPRAverage = plt.subplots(constrained_layout=True)
    IPRAverage.errorbar(Ws, np.apply_along_axis(np.mean, arr=IPR_var, axis=1), yerr = np.sqrt(IPR_varVar), fmt='x', capsize=5)
    IPRAverage.set_xlabel(f'W')
    IPRAverage.set_ylabel(r'$\mathrm{\langle IPR \rangle}$')
    IPRAverage.grid(True)


    _, dist_hist = plt.subplots(constrained_layout=True)
    dist_hist.hist(IPRs, bins=200)
    dist_hist.axvline(x=np.mean(IPRs), color='k', linestyle='--', label='mean')
    varIPR = np.sum((np.array(IPRs)-np.mean(IPRs))**2)/len(IPRs)
    dist_hist.axvline(x=np.mean(IPRs)+np.sqrt(varIPR), color='r', linestyle='-.', label=r'$\mathrm{\pm\sigma}$')
    dist_hist.axvline(x=np.mean(IPRs)-np.sqrt(varIPR), color='r', linestyle='-.')
    dist_hist.set_xlabel(f'IPR')
    dist_hist.set_ylabel(f'Occurences')
    dist_hist.grid(True)
    dist_hist.legend()

    _, ener_hist = plt.subplots(constrained_layout=True)
    ener_hist.hist(ener, bins=200)
    ener_hist.axvline(x=np.mean(ener), color='k', linestyle='--', label='mean')
    varEner = np.sum((np.array(ener)-np.mean(ener))**2)/len(ener)
    ener_hist.axvline(x=np.mean(ener)+np.sqrt(varEner), color='r', linestyle='-.', label=r'$\mathrm{\pm\sigma}$')
    ener_hist.axvline(x=np.mean(ener)-np.sqrt(varEner), color='r', linestyle='-.')
    ener_hist.set_xlabel(f'Energy [j]')
    ener_hist.set_ylabel(f'Occurences')
    ener_hist.grid(True)
    ener_hist.legend()


    _, gaussianApprox_ener  = plt.subplots(constrained_layout=True)
    gaussianApprox_ener.hist(ener, bins=200, density=True)
    gaussianApprox_ener.plot(np.linspace(np.min(ener), np.max(ener), 100), sp.stats.norm.pdf(np.linspace(np.min(ener), np.max(ener), 100), np.mean(ener), np.sqrt(varEner)))
    gaussianApprox_ener.grid(True)

    _, gaussianApprox_dist  = plt.subplots(constrained_layout=True)
    gaussianApprox_dist.hist(IPRs, bins=200, density=True)
    gaussianApprox_dist.plot(np.linspace(np.min(IPRs), np.max(IPRs), 100), sp.stats.norm.pdf(np.linspace(np.min(IPRs), np.max(IPRs), 100), np.mean(IPRs), np.sqrt(varIPR)))
    gaussianApprox_dist.grid(True)


    print(IPR_varVar, varIPR)

    plt.show()

__main__()
