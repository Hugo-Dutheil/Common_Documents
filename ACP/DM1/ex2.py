import numpy as np
import scipy as sp
import matplotlib.pyplot as plt
import sys
import os

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

def build_hamiltonian(e: np.array, t: float) -> any:
    N = len(e)
    return sp.sparse.diags(diagonals = (([-t]*(N-1)), e, [-t]*(N-1)), offsets=(-1,0,1), format='csr')


def shiftedPower(H: np.ndarray, e: np.array, t: float, tol: float = 1e-6, max_iter=10_000) -> tuple[float, np.array] :
    n = H.shape[0]
    guess = np.random.rand(n)
    guess/=np.linalg.norm(guess)
    prevGuess = guess
    lam = 0
    mu = np.min(e)-2.*t
    H_shifted = (H - sp.sparse.diags([mu]*n, offsets=0, format='csr'))
    for i in range(max_iter):
        guess = H_shifted@guess
        guess /= np.linalg.norm(guess)
        newLam = np.dot(guess,(H_shifted @guess))/(np.dot(guess,guess))
        # if np.abs(lam- newLam) < tol :
        if np.linalg.norm(guess-prevGuess) < tol:
            lam = newLam
#            print(i)
            break
        lam = newLam
        prevGuess = guess
#    print('From shiftedPOwer', np.all(np.isclose(H@guess, (lam+mu)*guess)))
    return lam+mu, guess

def findIPR (psy: np.array) -> float :
    return np.sum((psy)**4)

def computeIPRandEnerofEV (H: np.ndarray, e: np.array, t: float, tol: float = 1e-6, max_iter = 10_000) -> tuple[float, float] :
    lam, eigVect = shiftedPower(H, e, t, tol, max_iter)
#    print(findIPR(eigVect), np.all(np.isclose(H@eigVect, lam*eigVect)))
    return findIPR(eigVect), lam

def createRealizations (L: int, W: float, M: int, t: float) -> tuple[np.array, np.array] :
    print("I was called")
    loci = np.random.uniform(-W/2, W/2, (M, L))
    IPRs: np.array = np.zeros(M)
    ener: np.array = np.zeros(M)
    iteration = 0
    for i in range(len(loci)) :
#        iteration += 1
#        print(iteration)
        H = build_hamiltonian(loci[i], t)
        IPRs[i], ener[i] = computeIPRandEnerofEV(H, loci[i], t)

    return IPRs, ener

def energy (H: np.ndarray, v: np.array) -> float:
    return v.T@(H@v)

def writeFile(vect: np.array(float), outputFile) -> None :
    with open(outputFile, 'w') as f :
        [f.write(f'{coord}\n') for coord in vect]


def __main__ () -> None :


    OUTPUT_FILE = "eigvect_max.txt"
    if len(sys.argv) != 2 :
        raise ValueError(f"Wrong number of arguments, expecting 2 inputs {len(sys.argv)} were given. Aborting")
    try :
        e = np.loadtxt(sys.argv[1])
    except :
        raise Exception("Could not read the input file. Aborting")
    if (not os.path.isfile("eigvect_max.txt")) :
        with open(OUTPUT_FILE, 'w') as f :
            pass   # creates the file if it doesn't exist, I had problems with creating and writing in it immediatly in my write function
    t: float = 1.
    eig = np.loadtxt("eigvect_test.txt")
    eig = eig.flatten()
    H = build_hamiltonian(e, t)
    print(findIPR(eig))
    eigValMax, eigVectMax = shiftedPower(H, e, t)
    writeFile(np.array(eigVectMax), OUTPUT_FILE)
    psy: np.array = np.random.uniform(-1., 1., 100)
    H = build_hamiltonian(psy, t)
    print(f'the IPR of the largest eigen vector of psy is ', computeIPRandEnerofEV(build_hamiltonian(psy, t),psy,t)[0])
    print(f'fidelity of the eigen vector = ', np.linalg.norm(np.dot(eig,eigVectMax)))


    IPRs, ener = createRealizations(100, 2,  4000, t)
    IPR_var = []
    Ws = [.5, 1., 2., 4., 6.]
    [IPR_var.append(createRealizations(100, W, 4000, t)[0]) for W in Ws]
    IPR_var = np.array(IPR_var)
    IPR_varMean = np.apply_along_axis(np.mean, arr=IPR_var, axis=1)
    IPR_varVar = np.array([np.sum((IPR_var[i,:]-IPR_varMean[i])**2)/len(IPR_var[i,:]) for i in range(len(Ws)) ])
    means = np.apply_along_axis(np.mean, arr=IPR_var, axis=1)
    _, IPRAverage = plt.subplots(constrained_layout=True)
    IPRAverage.errorbar(Ws, means, yerr = np.sqrt(IPR_varVar), fmt='x', capsize=5)
    coeffs = np.polyfit(np.log(Ws), means, 1)
    IPRAverage.plot(Ws, coeffs[0]*np.log(Ws) + coeffs[1])
    IPRAverage.set_xlabel(f'W')
    IPRAverage.set_ylabel(r'$\mathrm{\langle IPR \rangle}$')
    IPRAverage.grid(True)


    _, dist_hist = plt.subplots(constrained_layout=True)
    dist_hist.hist(IPRs, bins=125)
    dist_hist.axvline(x=np.mean(IPRs), color='k', linestyle='--', label='mean')
    varIPR = np.sum((np.array(IPRs)-np.mean(IPRs))**2)/len(IPRs)
    dist_hist.axvline(x=np.mean(IPRs)+np.sqrt(varIPR), color='r', linestyle='-.', label=r'$\mathrm{\pm\sigma}$')
    dist_hist.axvline(x=np.mean(IPRs)-np.sqrt(varIPR), color='r', linestyle='-.')
    dist_hist.set_xlabel(f'IPR')
    dist_hist.set_ylabel(f'Occurences')
    dist_hist.grid(True)
    dist_hist.legend()

    _, ener_hist = plt.subplots(constrained_layout=True)
    ener_hist.hist(ener, bins=125)
    ener_hist.axvline(x=np.mean(ener), color='k', linestyle='--', label='mean')
    varEner = np.sum((np.array(ener)-np.mean(ener))**2)/len(ener)
    ener_hist.axvline(x=np.mean(ener)+np.sqrt(varEner), color='r', linestyle='-.', label=r'$\mathrm{\pm\sigma}$')
    ener_hist.axvline(x=np.mean(ener)-np.sqrt(varEner), color='r', linestyle='-.')
    ener_hist.set_xlabel(f'Energy [j]')
    ener_hist.set_ylabel(f'Occurences')
    ener_hist.grid(True)
    ener_hist.legend()


    _, gaussianApprox_ener  = plt.subplots(constrained_layout=True)
    gaussianApprox_ener.hist(ener, bins=125, density=True)
    gaussianApprox_ener.plot(np.linspace(np.min(ener), np.max(ener), 100), sp.stats.norm.pdf(np.linspace(np.min(ener), np.max(ener), 100), np.mean(ener), np.sqrt(varEner)))
    gaussianApprox_ener.set_xlabel(f'E [J]')
    gaussianApprox_ener.set_ylabel(f'Occurences')
    gaussianApprox_ener.grid(True)

    _, gaussianApprox_dist  = plt.subplots(constrained_layout=True)
    gaussianApprox_dist.hist(IPRs, bins=125, density=True, alpha=0.5)
    betaApprox = sp.stats.beta.pdf(np.linspace(np.min(IPRs), np.max(IPRs), 100), *sp.stats.beta.fit(IPRs, floc=0))
    gaussianApprox_dist.plot(np.linspace(np.min(IPRs), np.max(IPRs), 100), betaApprox, 'm--', label='beta fit')
    gammaApprox = sp.stats.gamma.pdf(np.linspace(np.min(IPRs), np.max(IPRs), 100), *sp.stats.gamma.fit(IPRs))
    gaussianApprox_dist.plot(np.linspace(np.min(IPRs), np.max(IPRs), 100), gammaApprox, 'g--', label='gamma fit')
    gaussianApprox_dist.plot(np.linspace(np.min(IPRs), np.max(IPRs), 100), sp.stats.norm.pdf(np.linspace(np.min(IPRs), np.max(IPRs), 100), np.mean(IPRs), np.sqrt(varIPR)), 'k--', label='Gaussian fit')
    logNormApprox = sp.stats.lognorm.pdf(np.linspace(np.min(IPRs), np.max(IPRs), 100), *sp.stats.lognorm.fit(IPRs))
    gaussianApprox_dist.plot(np.linspace(np.min(IPRs), np.max(IPRs), 100), logNormApprox, 'r--', label='log-Normal fit')
    gaussianApprox_dist.set_xlabel(f'IPR')
    gaussianApprox_dist.set_ylabel(f'Occurences')
    gaussianApprox_dist.grid(True)
    gaussianApprox_dist.legend()


    print(np.mean(ener), varEner, np.mean(IPRs), varIPR)
    print(*sp.stats.gamma.fit(IPRs),*sp.stats.lognorm.fit(IPRs) )

    plt.show()

__main__()
