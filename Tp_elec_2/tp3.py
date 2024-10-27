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

gain2 = 20.*np.log10(Vout2/Vin2)

R1=1000.
R2=10000.
R3 = 10000.
C1=10.**-5
def funcTransTh(w) :
    return np.sqrt(((C1*R1*R3*w + C1*R2*R3*w)**2 + R3**2)/((C1*R1*R2*w)**2 + R2**2))
vectFunc = np.vectorize(funcTransTh)
ThCurve = 20.*np.log10(vectFunc(2.*np.pi*freq))
fig, gain_freq = plt.subplots(constrained_layout=True)
gain_freq.semilogx(freq, ThCurve, label=f'Valeurs théoriques')
gain_freq.semilogx(freq, gain, 'x', label=f'Valeurs mesurées')
gain_freq.set_xlabel(f'f [Hz]')
gain_freq.set_ylabel(f'gain [dB]')
gain_freq.grid(True)
gain_freq.legend()
R4=100.
R5=10000.
R6=10000.
C2=2.2*10**-8

def funcTransTh2(f):
    omega = 2.*np.pi*f
    numerator_real = 1
    numerator_imag = omega * R4 * C2
    # Real and imaginary parts of the denominator: 1 + jωC2(R6 + R4)
    denominator_real = 1
    denominator_imag = omega * C2 * (R6 + R4)

    # Compute the magnitude (norm) of the transfer function |H(ω)| = |numerator / denominator|
    numerator_magnitude = np.sqrt(numerator_real**2 + numerator_imag**2)
    denominator_magnitude = np.sqrt(denominator_real**2 + denominator_imag**2)
    return (R6 / R5) * (numerator_magnitude / denominator_magnitude)
funcVect2 = np.vectorize(funcTransTh2)
ThCurve2 = 20.*np.log10(funcVect2(freq2))
fig, gain_freq2 = plt.subplots(constrained_layout=True)
gain_freq2.semilogx(freq2, gain2, 'x', label=f'Valeurs mesurées')
gain_freq2.semilogx(freq, ThCurve2, label=f'Valeurs théoriques')
gain_freq2.set_xlabel(f'f [Hz]')
gain_freq2.set_ylabel(f'gain [dB]')
gain_freq2.grid(True)
gain_freq2.legend()

#passe bande :
freqPB = [1, 5., 10., 20., 40., 80., 160., 320.,640., 1280.,2500., 5000., 10000., 20000., 40000., 80000., 160000]
gainPB = [2., 10.5, 15.3, 19., 20., 20.4, 20.3, 20.,19., 15., 9., 6.8, -1.8, -7.8, -12.4, -17.8, -20.2]
# def restabalize(x):
#     return 20.*np.log10((np.exp(x/10.))/0.2)
# restabalizer = np.vectorize(restabalize)
# gainPB = restabalizer(gainPB)
# print(len(freqPB), len(gainPB))
R1:float = 1000.
R2:float = 10000.
R3:float = 10000.
R4:float = 100.
R5:float = 10000.
R6:float = 10000.

C1:float = 10.**-5
C2:float = 22. * (10.**-9)

def gainThPB(f) :
    w = 2.* np.pi * f
    return np.sqrt( ((C2*R4*w)**2 + 1.)*((C1*w*(R1+R2))**2 + 1.) / (((C1*R1*w)**2 + 1.) * ((C2*w*(R4+R6))**2 + 1.))  )
gainizedPB = np.vectorize(gainThPB)
ZegainThPB = 20.*np.log10(gainizedPB(freqPB))
fig, gainPBGraph = plt.subplots(constrained_layout=True)
gainPBGraph.semilogx(freqPB, gainPB, 'x', label=f'Measured values')
gainPBGraph.semilogx(freqPB, ZegainThPB, label=f'gain théorique')
gainPBGraph.set_xlabel(f'f [Hz]')
gainPBGraph.set_ylabel(f'gain [dB]')
gainPBGraph.grid(True)
gainPBGraph.legend()

plt.show()
