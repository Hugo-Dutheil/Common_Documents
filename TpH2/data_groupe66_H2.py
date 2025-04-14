import numpy as np
import matplotlib.pyplot as plt

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

position_canon = 28.3
offset_angle = 90.  # degrés
earth_H_field_dir = 10.

earth_H_field_intensity = 36.


# first experiment

r_voltage1 = (position_canon - np.array([24.3, 23.9, 23.6, 23.2, 22.8, 22.1, 21.8, 21.1, 20.8, 20.2, 19.4, 18.1, 17.0])) / 2.

intensities1 = np.array([1.99, 1.89, 1.81, 1.70, 1.59, 1.50, 1.40, 1.30, 1.20, 1.10, 1.00, 0.90, 0.80])


r_voltage2 = (position_canon - np.array([23.6, 23.0, 22.6, 22.4, 21.8, 21.3, 20.8, 20.1, 19.8, 18.8, 17.7, 16.7])) /2.

intensities2 = np.array([2.00, 1.90, 1.80, 1.70, 1.60, 1.50, 1.40, 1.30, 1.20, 1.10, 1.00, 0.90])


r_voltage3 = (position_canon - np.array([23.9, 23.6, 23.1, 22.7, 22.3, 21.8, 21.2, 20.6, 19.8, 19.1, 18.1, 17.2, 15.9]))/2.

intensities3 = np.array([2.00, 1.90, 1.80, 1.70, 1.60, 1.50, 1.40, 1.30, 1.20, 1.10, 1.00, 0.90, 0.80])


voltages_1 = np.array([218., 260., 240.])
print((position_canon - r_voltage1[0]*2.)/2.)
exp1, R_UI = plt.subplots(constrained_layout=True)
R_UI.errorbar(np.sqrt(220.)/intensities1, r_voltage1, xerr=0.1, yerr=0.1,fmt='x', c='r', capsize=5, label=f'V = 220 [V]')
R_UI.errorbar(np.sqrt(260.)/intensities2, r_voltage2, xerr=0.1, yerr=0.1,fmt='1', c='b', capsize=5, label=f'V = 260 [V]')
R_UI.errorbar(np.sqrt(240.)/intensities3, r_voltage3, xerr=0.1, yerr=0.1,fmt='+', c='k', capsize=5, label=f'V = 240 [V]')
R_UI.set_xlabel(r'$\mathrm{\sqrt{U}/I [V^{1/2}A^{-1}]}$ ') 
R_UI.set_ylabel(f'r [cm]')
R_UI.grid(True)
R_UI.legend()
coef1 = np.polyfit(np.sqrt(220.)/intensities1, r_voltage1, 1)
coef2 = np.polyfit(np.sqrt(260.)/intensities2,r_voltage2, 1)
coef3 = np.polyfit(np.sqrt(240.)/intensities3,r_voltage3,  1)
R_UI.plot(np.sqrt(220.)/intensities1, coef1[0]*np.sqrt(220.)/intensities1 + coef1[1], 'r--')
R_UI.plot(np.sqrt(260.)/intensities2, coef2[0]*np.sqrt(260.)/intensities2 + coef2[1], 'b--')
R_UI.plot(np.sqrt(240.)/intensities3, coef3[0]*np.sqrt(240.)/intensities3 + coef3[1], 'k--')

plt.show()



#  second experiment

intensity_2 = 1.195

r_fU = (position_canon - np.array([21.1, 20.5, 20.1, 19.8, 19.4, 19.1, 19.0, 18.8, 18.7, 18.4, 18.3]))/2.

voltages_2 = np.array([200., 210., 220., 230, 240., 250., 260., 270., 280., 290., 300.])


#  third experiment

r_0 = (position_canon - 19.8) / 2.

r_theta = (position_canon - np.array([21.4, 22.4]))/2.

theta = offset_angle - np.array([81., 74])  # degrés

voltage_3 = 240.

intensity_3 = 1.195


# plt.plot(intensities1, r_voltage1)

# plt.plot(intensities2, r_voltage2)

# plt.plot(intensities3, r_voltage3)

# plt.plot(voltages_2,r_fU)

plt.show()
