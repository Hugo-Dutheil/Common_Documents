import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.special import factorial, gamma

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

def poissonFit(k, mean):
    k = np.array([int(_k) for _k in k])
    return np.exp(-mean)*mean**k / factorial(k)

def poissonSmooth(k, mean):
    k = np.array(k)
    return np.exp(-mean) * mean**k / gamma(k + 1)

# name = "./nucléaire/cs137_Al"
# numbers = ["0", "1", "2", "4", "8", "16", "30"]
# extension = ".TKA"
name = "./Jour 2/Sr90_Al"
numbers = ["1", "2", "4", "8", "16", "30"]
extension = ".TKA"
markerBank = ['x', 's', 'o', '3', 'D', '.']

files = [name + num + extension for num in numbers]

_, shielding = plt.subplots(constrained_layout=True)
_, meansPlot = plt.subplots(constrained_layout=True)
means = []

for i,file in enumerate(files) :
    print(file)
    with open(file, "r") as f:
        print(f._checkReadable() )
        data = []
        while(True):
            line = f.readline()
            if not line:
                break
            data.append(int(line))

        data = np.array(data[0:])
        count = np.bincount(data)/len(data)
        x1 = np.arange(count.size)
        x1Smooth = np.linspace(0, count.size, 500)
        fit, _ = curve_fit(poissonFit, x1, count)
    means.append([fit, poissonSmooth(fit, fit)])

    shielding.plot(x1, count, linestyle='--', marker=markerBank[i], label = f'{numbers[i]} sheets')

shielding.semilogx()

shielding.set_xlabel(r'counts per $\mathrm{\Delta t = 100 \mu s}$')
shielding.set_ylabel("distribution of occurances")
shielding.grid(True)
shielding.legend()

means = np.array(means)
meansPlot.scatter(means[:,0], means[:,1], marker='3', s=50, label=r'counts per $\mathrm{\Delta t = 100 \mu s}$')
meansPlot.scatter(np.arange(means.shape[0]), means[:,1], marker='s', s=50, label=f'counts per number of caps')
meansPlot.set_xlabel("counts")
meansPlot.set_ylabel("distribution of occurances")
meansPlot.legend()
meansPlot.grid(True)

plt.show()
