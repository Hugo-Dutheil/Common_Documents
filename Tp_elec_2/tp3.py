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
gain_freq.semilogx(freq, ThCurve, label=f'Theoretical curve')
gain_freq.semilogx(freq, gain, 'x', label=f'Measured values')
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
gain_freq2.semilogx(freq2, gain2, 'x', label=f'Measured values')
gain_freq2.semilogx(freq, ThCurve2, label=f'Theoretical curve')
gain_freq2.set_xlabel(f'f [Hz]')
gain_freq2.set_ylabel(f'gain [dB]')
gain_freq2.grid(True)
gain_freq2.legend()

#passe bande :
freqPB = [1,2,5,10,20,50,100,200,500,1000,2000,3000,4000,5000,8000,15000,20000,25000,30000,40000,50000,60000,70000,80000,90000,100000,120000,
140000,160000,180000,200000,250000,300000,350000,400000,450000,500000,550000,600000,700000,800000,900000,1000000,2000000]
gainPB = [-30,-25.7,-20,-15.68,-12.48,-10.68,-10.28,-9.99,-8.98,-7.3,-5.62,-5.06,-4.83,-4.72,-4.63,-4.74,-4.91,-5.12,-5.36,-5.94,
-6.57,-7.24,-7.88,-8.49,-9.06,-9.59,-10.45,-11.14,-11.71,-12.24,-12.93,-15.07,-17.51,-21,-24.91,-27.22,-28.9,-30.03,-30.93,-32.24,
-33.16,-33.64,-33.9,-34.4]
def restabalize(x):
    return 20.*np.log10((np.exp(x/10.))/0.2)
restabalizer = np.vectorize(restabalize)
gainPB = restabalizer(gainPB)
print(len(freqPB), len(gainPB))
fig, gainPBGraph = plt.subplots(constrained_layout=True)
gainPBGraph.semilogx(freqPB, gainPB, 'x', label=f'Measured values')
gainPBGraph.set_xlabel(f'f [Hz]')
gainPBGraph.set_ylabel(f'gain [dB]')
gainPBGraph.grid(True)
gainPBGraph.legend()

plt.show()
