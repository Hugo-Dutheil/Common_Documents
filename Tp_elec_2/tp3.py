import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pandas._libs.hashtable import value_count


fs = 25
params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)
data = pd.read_csv(r"~/Documents/Common_Documents/Tp3/Tp_elec2_Partie3.csv", sep=',', decimal='.')
freq = data["frequence"]
Vin = data["Vin"]
Vout = data["Vout"]

gain = 10.*np.log(Vout/Vin)
print(gain.shape)
print(freq)

def funcTransTh(f) :
    return (np.sqrt((0.0121*(f**2) +1)/(0.0001*(f**2) + 1)))
vectFunc = np.vectorize(funcTransTh)
ThCurve = 8.5*np.log(vectFunc(2.*np.pi*freq))
fig, gain_freq = plt.subplots(constrained_layout=True)
gain_freq.semilogx(freq, ThCurve, label=f'Theoretical curve')
gain_freq.semilogx(freq, gain, 'x', label=f'Measured values')
gain_freq.set_xlabel(f'f [Hz]')
gain_freq.set_ylabel(f'gain [dB]')
gain_freq.grid(True)
gain_freq.legend()
plt.show()
