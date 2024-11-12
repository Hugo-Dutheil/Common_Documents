from matplotlib.lines import lineStyles
import numpy as np
import matplotlib.pyplot as plt
from numpy._typing import _16Bit

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

t_ambiant = 23. + 273.15
pressionAmbiante = 981. #hPa

#experience 1
Vinput = 104.
#en mV
Vin = np.array([0.0245, 0.0250, 0.0279, 0.0291, 0.0307, 0.0327, 0.0345, 0.0362, 0.038, 0.0398, 0.0418, 0.0439, 0.0463, 0.049, 0.0447, 0.04, 0.0466, 0.0496, 0.0478])
Vp = np.array([0.118, 0.2, 0.295, 0.42, 0.572, 0.745, 0.913, 1.175, 1.425, 1.7215, 2.066, 2.436, 2.852, 3.279, 3.749, 5.27, 6.29, 7.25, 8.27])
Vout = np.array([0.0252, 0.0271, 0.0283, 0.0301, 0.032, 0.0344, 0.363, 0.0393, 0.0418, 0.0445, 0.0475, 0.051, 0.0532, 0.0557, 0.0563, 0.0532, 0.0612, 0.065, 0.0643])

VinD = np.array([0.503, 0.563, 0.0557, 0.0561, 0.0545, 0.0529, 0.0505, 0.0489, 0.0455, 0.0432, 0.0418, 0.0399, 0.0382, 0.0359, 0.035, 0.0308, 0.0273, 0.0233, 0.0167])
VpD = np.array([5.92, 4.361, 3.258, 2.6505, 2.149, 1.694, 1.364, 1.087, 0.817, 0.625, 0.495, 0.383, 0.2875, 0.22, 0.166, 0.127, 0.0932, 0.0662, 0.0455])
VoutD = np.array([0.0623, 0.062, 0.0613, 0.0593, 0.0575, 0.056, 0.0532, 0.0499, 0.0466, 0.0442, 0.0419, 0.0403, 0.0384, 0.0361, 0.0337, 0.0309, 0.0273, 0.0233, 0.0166])

tempCN = np.array([75.5, 124.4, 174.6, 226., 275., 326., 375., 429., 478., 527., 577.2, 626.2, 676., 725.3, 775.2, 836., 880.2, 928.9, 977.8])
tempCN += 273.15

tempCND = np.array([971., 918., 868.7, 819.2, 773.2, 724.2, 672.5, 625.3, 572.2, 521.3, 473., 423.2, 371.6, 325.2, 274.2, 225.1, 174.9, 125.2, 74.6])
tempCND += 273.15

#experience 2

tempA_in = np.array([32.2, 31.9, 31.7, 31.4, 31.1, 30.9, 30.6, 30.4, 30.1, 29.9, 29.7, 29.5, 29.4, 29.2, 29., 28.8, 28.7, 28.5, 28.4, 28.3])
tempA_out = np.array([22.2,22.3,22.3,22.4,22.5,22.5,22.5,22.6,22.7, 22.8,22.8,22.8,22.9,23.,23.,23.1,23.2,23.2,23.3,23.3])

tempAg_in = np.array([31.6,31.5,31.5,31.5,31.4,31.3,31.3,31.2,31.2,31.1,31.1,31.,31.,30.9,30.9,30.8, 30.8,30.8,30.7,30.7])
tempAg_out = np.array([21.9,22.,22.,22.,22.,22.1, 22.1,22.2,22.2,22.3,22.3,22.3,22.4,22.4,22.5,22.5,22.6,22.6,22.6,22.7])

tempV_in = np.array([33.6,33.3,32.8,32.8,32.6,32.3,32.,31.8,31.6,31.4,31.2,31.,30.8,30.6,30.4,30.1,30.,29.9,29.7,29.6])
tempV_out = np.array([22.,22.,22.,22.1,22.2,22.2,22.3,22.3,22.4,22.4,22.5,22.5,22.5,22.6,22.7,22.7,22.8,22.8,22.8,22.9])

print(tempA_in.size, tempA_out.size, tempAg_in.size, tempAg_out.size, tempV_in.size, tempV_out.size)

times = 5.*np.arange(0, 20)
print(times.size)

TempErrorCN = 1.
TensionErrorCN = 0.1

fig, TensionCN = plt.subplots(constrained_layout=True)
TensionCN.errorbar(tempCN **4-t_ambiant**4, Vp-Vin, label=f'Rising', fmt = 'x', capsize=5, xerr=TempErrorCN, yerr=TensionErrorCN, c='r')
TensionCN.errorbar(tempCND**4 -t_ambiant**4, VpD-VinD, label=f'Decreasing', fmt = '+', capsize=5, xerr=TempErrorCN, yerr=TensionErrorCN, c='b')
TensionCN.set_xlabel(r'$\mathrm{T^4 -T_0^4}$ [K]')
TensionCN.set_ylabel(r'$\mathrm{V -V_0}$ [mV]')

#fit rising temp
coeffR = np.polyfit(tempCN**4 - t_ambiant**4, Vp-Vin, 1)
fitR = coeffR[0]*(tempCN**4 -t_ambiant**4) + coeffR[1]
#fitR = coeffR[0]*(tempCN**4) + coeffR[1]*(tempCN**3) + coeffR[2]*(tempCN**2) + coeffR[3]*(tempCN) + coeffR[4]
TensionCN.plot(tempCN**4 -t_ambiant**4, fitR, c='r', label=r'fit $y_{heating}$')
print(f'premier fit ', coeffR)

coeffRD = np.polyfit(tempCND**4 - t_ambiant**4, VpD-VinD, 1)
fitRD = coeffRD[0]*(tempCND**4 -t_ambiant**4) + coeffRD[1]
#fitRD = coeffRD[0]*(tempCND**4) + coeffRD[1]*(tempCND**3) + coeffRD[2]*(tempCND**2) + coeffRD[3]*(tempCND) + coeffRD[4]
TensionCN.plot(tempCND**4 -t_ambiant**4, fitRD, c='b', label=r'fit $y_{cooling}$')
print(f'second fit ', coeffRD)

TensionCN.grid(True)
TensionCN.legend()

xd = 0.53
S1 = np.pi*(0.05**2)
Sd = np.pi*(0.06**2)
sigma = 5.67*(10**(-8))
PuissancePlanck = sigma*(tempCN**4)*S1*Sd/(2.*np.pi* xd**2)
PuissancePlanckD = sigma*(tempCND**4)*S1*Sd/(2.*np.pi* xd**2)
Puissance0 = sigma*(t_ambiant**4)*S1*Sd/(2.*np.pi* xd**2)

Cdet = np.mean((Vp-Vin)/(PuissancePlanck -Puissance0))
CdetD = np.mean((VpD-VinD)/(PuissancePlanckD -Puissance0))
delta = Cdet*S1*Sd*sigma/(2.*np.pi*(xd**2))
print(f'delta' ,delta)
deltaD = CdetD*S1*Sd*sigma/(2.*np.pi*(xd**2))
# cdet = np.mean((2.*np.pi*(xd**2))*(Vp -Vin)/(S1*Sd*5.67*(10**(-8))*(tempCN**4 - t_ambiant**4)))
# cdetD = np.mean((2.*np.pi*(xd**2))*(VpD -VinD)/(S1*Sd*5.67*(10**(-8))*(tempCND**4 - t_ambiant**4)))
# cdet = (2.*10**(-13))/((S1*Sd*5.67*(10**(-8)))/(2.*np.pi*(xd**2)))
cdetfit = 2.*np.pi*(xd**2)*delta/(S1*Sd*sigma)
cdetfitD = 2.*np.pi*(xd**2)*deltaD/(S1*Sd*sigma)
cdetfit2 = 2.*np.pi*(xd**2)*np.exp(-23.48)/(S1*Sd*sigma)
cdetfit2D = 2.*np.pi*(xd**2)*np.exp(-26.26)/(S1*Sd*sigma)

print(f'comparaison de delta', delta, np.exp(-24.47))

#print(f'autre cdet ', cdet, cdetD)
print(f'cdet fit = ', cdetfit, cdetfitD, cdetfit2, cdetfit2D)
print(f'Cdet', Cdet, CdetD)

s_b, stef_boltz = plt.subplots(constrained_layout=True)
stef_boltz.errorbar(tempCN, Vp-Vin+ delta*(tempCN**4), fmt='1', c='r', label=r'$\langle C_{det, heating} \rangle$')
stef_boltz.errorbar(tempCND, VpD-VinD+ deltaD*(tempCND**4), fmt='x', c='b', label=r'$\langle C_{det, cooling} \rangle$')

coeffSB = np.polyfit(np.log(tempCN), np.log(Vp-Vin+ delta*(tempCN**4)), 1)
coeffSBD = np.polyfit(np.log(tempCND), np.log(VpD-VinD+ deltaD*(tempCND**4)), 1)
fitSB = np.exp(coeffSB[0]*np.log(tempCN) + coeffSB[1])
fitSBD = np.exp(coeffSBD[0]*np.log(tempCND) + coeffSBD[1])
print(f'CoeffSb ', coeffSB, coeffSBD)
stef_boltz.plot(tempCN, fitSB, c='r', label=r'fit $y_{S-B, heating}$')
stef_boltz.plot(tempCND, fitSBD, c='b', label=r'fit $y_{S-B, cooling}$')
stef_boltz.loglog()
stef_boltz.set_xlabel(f'T [K]')
stef_boltz.set_ylabel(r'$V-V_0 + \delta T^4$ [mV]')
stef_boltz.grid()
stef_boltz.legend()


"""
S1 = #surface de detectuib
Sd = #surface du diaphragme
xd = 44. #distance du diaphragm au détécteur
sigma = #puissance du four...?

def thVal(T) :
    return S1*Sd*sigma*(T**4 - t_ambiant**4)/(2.*np.pi*xd)
"""


TempError = 0.001

phiA =  tempA_in - tempA_out
phiAg = (tempAg_in - tempAg_out)/tempAg_out
phiV = (tempV_in - tempV_out)/tempV_out

spherique, temp_temps = plt.subplots(constrained_layout=True)
temp_temps.errorbar(times, phiAg/(1.+1.5*phiAg), yerr=TempError, fmt='+', c='k', capsize=5, label=f'Silver coated' )
temp_temps.errorbar(times, phiV/(1.+1.5*phiV), yerr=TempError, fmt='1', c='r', capsize=5, label=f'rough vacuum' )
temp_temps.semilogy()
temp_temps.set_xlabel(f't [s]')
temp_temps.set_ylabel(r'$\mathrm{\frac{\Phi}{1 + 1.5\Phi}}$')
temp_temps.grid(True)

spherique, temp_tempsNE = plt.subplots(constrained_layout=True)
temp_tempsNE.errorbar(times, phiA/(tempA_out), yerr=TempError, fmt='x', c='b', capsize=5, label=f'Air filled' )
temp_tempsNE.semilogy()
temp_tempsNE.set_xlabel(f't [s]')
temp_tempsNE.set_ylabel(r'$\mathrm{\frac{\theta}{\theta_0}}$')
temp_tempsNE.grid(True)

coeffA = np.polyfit(times, np.log(phiA/tempA_out), 1)
fitA = np.exp(coeffA[0]*times + coeffA[1])
print(f'Coeff fit Air = ',coeffA)
temp_tempsNE.plot(times, fitA, c='b', label=r'fit $y_{air}$')

coeffV = np.polyfit(times, np.log(phiV/(1. + 1.5*phiV)), 1)
fitV = np.exp(coeffV[0]*times + coeffV[1])
print(f'Coeff fit vide = ',coeffV)
temp_temps.plot(times, fitV, c='r', label=r'fit $y_{vacuum}$')

coeffAg= np.polyfit(times, np.log(phiAg/(1. + 1.5*phiAg)), 1)
fitAg = np.exp(coeffAg[0]*times + coeffAg[1])
print(f'Coeff fit argent = ',coeffAg)
temp_temps.plot(times, fitAg, c='k', label=r'fit $y_{silver}$')

temp_temps.legend()
temp_tempsNE.legend()

temp, temp = plt.subplots(constrained_layout=True)
temp.plot(tempCN, Vp-Vin, c='r', marker='x', linewidth=0, label=f'Rising')
temp.plot(tempCND, VpD- VinD, c = 'b', marker='1', linewidth=0, label=f'Decreasing')
temp.set_xlabel(f'T [K]')
temp.set_ylabel(r'$V - V_0$ [V]')
temp.grid(True)
temp.legend()


fig, axs = plt.subplots(3, 1, figsize=(10, 12), sharex=True)

# Plot the first graph
axs[0].scatter(times, tempA_in, color='blue', marker='x', linewidth=2)
axs[0].scatter(times, tempA_out, color='r', marker='1', linewidth=2)
axs[0].set_ylabel(r'$T_{air}$ [K]')
axs[0].grid(True)

# Plot the second graph
axs[1].scatter(times, tempAg_in, color='blue', marker='x', linewidth=2)
axs[1].scatter(times, tempAg_out, color='r', marker='1', linewidth=2)
axs[1].set_ylabel(r'$T_{silver}$ [K]')
axs[1].grid(True)

# Plot the third graph
axs[2].scatter(times, tempV_in, color='blue', marker='x', linewidth=2)
axs[2].scatter(times, tempV_out, color='r', marker='1', linewidth=2)
axs[2].set_ylabel(r'$T_{vacuum}$ [K]')
axs[2].set_xlabel('t [s]')
axs[2].grid(True)
plt.show()
