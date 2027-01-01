import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.special import factorial, gamma
from scipy.stats import poisson

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

def poissonFit(k, mean):
    k = [int(_k) for _k in k]
    return np.exp(-mean)*mean**k / factorial(k)
def poissonSmooth(k, mean):
    k = np.array(k)
    return np.exp(-mean) * mean**k / gamma(k + 1)

with open("./Jour 1/CS137_poisson2.TKA", "r") as f:
    data1 = []
    while(True):
        line = f.readline()
        if not line:
            break
        data1.append(int(line))
with open("./Jour 1/CS137_poisson_5cm.TKA", "r") as f:
    data2 = []
    while(True):
        line = f.readline()
        if not line:
            break
        data2.append(int(line))
with open("./Jour 1/CS137_poisson_9_5cm.TKA", "r") as f:
    data7 = []
    while(True):
        line = f.readline()
        if not line:
            break
        data7.append(int(line))

data1 = np.array(data1)
count1 = np.bincount(data1)/len(data1)
data2 = np.array(data2)
count2 = np.bincount(data2)/len(data2)
data7 = np.array(data7)
count7 = np.bincount(data7)/len(data7)

fit1, _ = curve_fit(poissonFit, np.arange(count1.size), count1)
fit2, _ = curve_fit(poissonFit, np.arange(count2.size), count2)
fit7, _ = curve_fit(poissonFit, np.arange(count7.size), count7)
print(fit1)

x1 = np.arange(0, count1.size, 0.01)
x2 = np.arange(0, count2.size, 0.01)
x7 = np.arange(0, count7.size, 0.01)

width = 0.8
# New width for side-by-side bars
new_width = width / 3

# Shift positions
x_pos1 = np.arange(count1.size) - new_width  # shift left
x_pos2 = np.arange(count2.size)              # center
x_pos7 = np.arange(count7.size) + new_width  # shift right

# Plot bars
plt.bar(x_pos1, count1, width=new_width, alpha=0.7, label='0 cm')
plt.bar(x_pos2, count2, width=new_width, alpha=0.7, label='2 cm')
plt.bar(x_pos7, count7, width=new_width, alpha=0.7, label='7 cm')

# Plot poisson fits (aligned to the center of the corresponding bar groups)
plt.plot(x1, poissonSmooth(x1, fit1), color='blue', linestyle='-')
plt.plot(x2, poissonSmooth(x2, fit2), color='orange', linestyle='--')
plt.plot(x7, poissonSmooth(x7, fit7), color='green', linestyle='-.')
print(fit1, fit2, fit7)

plt.scatter(fit1, poissonSmooth(fit1, fit1), color='red', marker='*', label=f'computed mean')
plt.scatter(fit2, poissonSmooth(fit2, fit2), color='red', marker='*')
plt.scatter(fit7, poissonSmooth(fit7, fit7), color='red', marker='*')

plt.xlabel(r'counts per $\mathrm{\Delta t = 100 \mu s}$')
plt.ylabel("distribution of occurances")
plt.legend()
plt.grid(True)
plt.show()
