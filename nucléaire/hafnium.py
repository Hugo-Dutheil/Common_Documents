import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

with open("./long_measurement.tka", "r") as f:
    data = []
    while(True):
        line = f.readline()
        if not line:
            break
        data.append(int(line))

time = 70*3600 # [s]

cutoff = 300
filterData = np.array(data[cutoff:])
# concat = 5
# concatData = np.empty(filterData.size//concat)
# for i in range(filterData.size//concat):
#     concatData[i] = (filterData[i*concat] + filterData[i*concat+1]+ filterData[i*concat+2]+ filterData[i*concat+3]+ filterData[i*concat+4])/concat
# 
# filterData = concatData
# channels = (np.arange(len(filterData))*concat + cutoff)*5.6/ 249

channels = (np.arange(len(filterData)) + cutoff)*5.6/ 249
print(channels)


def fitFunc(t, A, tau, B):
    return A*np.exp(-t/tau) + B

fit, cov = curve_fit(fitFunc, channels, filterData)
A, tau, B = fit
y = fitFunc(channels, *fit)

J = np.zeros((len(channels), 3))

J[:,0] = np.exp(-channels/tau)                 # ∂f/∂A
J[:,1] = A*np.exp(-channels/tau)*(channels/tau**2)  # ∂f/∂tau
J[:,2] = 1                                     # ∂f/∂B

# propagate covariance
sigma = np.sqrt(np.einsum('ij,jk,ik->i', J, cov, J))
sigmaData = np.sqrt(y)

sigmaTotal = np.sqrt(sigmaData**2 + sigma**2)

plt.figure()
plt.scatter(channels, filterData, s=5)

plt.plot(channels, y, c='r', label=f'fit: {A:.1f}' + r'$\cdot$' + f'exp[-t/{tau:.1f}] + {B:.1f}')
print(cov)
plt.fill_between(channels, y - 3*sigma, y + 3*sigma, color='r', alpha=0.4, label=r'3 $\sigma$ confidence for fit')
plt.fill_between(channels, y - sigmaData, y + sigmaData, color='g', alpha=0.4, label='1 $\sigma$ confidence over data')

plt.xlabel("Delay added, t [µs]")
plt.ylabel("Counts")
plt.grid(True)
plt.legend()

plt.figure()
plt.scatter(np.arange(len(data[2:])), data[2:], s=5, label=f'data points')
plt.vlines(248, ymax=1e5, ymin=1e0, color='r', linestyle='--', label=f'Peak channel: 248')
plt.semilogy()
plt.xlabel(f'Channels')
plt.ylabel(f'Counts')
plt.grid(True)
plt.legend()

plt.show()

