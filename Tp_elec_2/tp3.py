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
data = pd.read_csv(r"~/Documents/Common_Documents/Tp_elec_2/Tp_elec2_Partie3.csv", sep=',', decimal='.')
freq = np.array(data["frequence"], dtype=np.float32)
Vin = data["Vin"]
Vout = data["Vout"]

gain = 10.*np.log(Vout/Vin)
print(gain.shape)
print(freq)

data2 = pd.read_csv(r"~/Documents/Common_Documents/Tp_elec_2/Tp_elec2_Partie2.csv", sep=',', decimal='.')
freq2 = data2["frequence1"]
Vin2 = data2["Vin1"]
Vout2 = data2["Vout1"]

gain2 = 10.*np.log(Vout2/Vin2)

R1=1000.
R2=10000.
R3 = 10000.
C1=10.**-5
def funcTransTh(w) :
    return np.sqrt(((C1*R1*R3*w + C1*R2*R3*w)**2 + R3**2)/((C1*R1*R2*w)**2 + R2**2))
vectFunc = np.vectorize(funcTransTh)
ThCurve = 8.5*np.log(vectFunc(2.*np.pi*freq))
fig, gain_freq = plt.subplots(constrained_layout=True)
gain_freq.semilogx(freq, ThCurve, label=f'Theoretical curve')
gain_freq.semilogx(freq, gain, 'x', label=f'Measured values')
gain_freq.set_xlabel(f'f [Hz]')
gain_freq.set_ylabel(f'gain [dB]')
gain_freq.grid(True)
gain_freq.legend()

def funcTransTh2(f):
    return (np.sqrt((1.+4.84*(10**(-12))*(f**2))/(1. + 4.94*(10**(-8))*(f**2))))
vectFunc2 = np.vectorize(funcTransTh2)
ThCurve2 = 10.*np.log(vectFunc2(2*np.pi*freq2))

fig, gain_freq2 = plt.subplots(constrained_layout=True)
gain_freq2.semilogx(freq2, gain2, 'x', label=f'Measured values')
gain_freq2.semilogx(freq, ThCurve2, label=f'Theoretical curve')
gain_freq2.set_xlabel(f'f [Hz]')
gain_freq2.set_ylabel(f'gain [dB]')
gain_freq2.grid(True)
gain_freq2.legend()



plt.show()
