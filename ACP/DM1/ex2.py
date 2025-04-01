import numpy as np
import scipy as sp


def build_hamiltonian(e: np.array, basis: NDArray, t: float) -> Any:
    ret = np.zeros(shape=(len(e), len(e)))
    for i in range (len(e)-1) :
        ret += e*(basis[i]@basis[i].T) -t*(basis[i]@(basis[i+1].T)) - t* (basis[i+1]@(basis.T))
    return sp.sparse.csr_matrix(ret)

def shiftedPower(H: NDArray) -> tuple[float, np.array]:
    

def __main__ () -> None :
    t: float = 1.
    e = np.loadtxt("ei_test.txt")
    N = len(e)
    basis = np.eye(N)
    print(build_hamiltonian(e, basis, t).todense())

__main__()
