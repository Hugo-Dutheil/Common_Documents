import numpy as np
import matplotlib.pyplot as plt


params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)


angle_bi = -60. #degrees from vertical axis for bipolar
angle_tri = -110.

I_in: np.array = np.array([])
V_in: np.array = np.array([1., 2., ])
theta_max: float = 60
rpm_max = 930
deltaRPM = 30
deltaI = 0.05
deltaV = 0.1

#bipolaire
I: np.array = np.array([0.64, 0.69, 0.59, 0.49, 0.31, 0.23, 0.64, 0.67, 0.75, 0.76, 0.42, 0.54, ])
V: np.array = np.array([2.97, 3.68, 4.4, 3.85, 2.94, 2.50, 4.7, 4.95, 5.3, 5.2, 3.36, 4.0, ])
omega: np.array = np.array([681., 950., 1320., 1095., 550., 290., 1335., 1380., 1530., 1730., 770., 1120.])
v_sans = 1.38
i_sans = 1.58
R_ir = v_sans/i_sans
Veff = I*R_ir
deltaRir = (deltaV*i_sans + deltaI*v_sans)/i_sans**2
deltaVeff = I*deltaRir + R_ir*deltaI

#tripolaire
v_vide = 3.30
i_vide = 1.06
I3: np.array = np.array([0.32, 0.33, 0.34, 0.35, 0.36, 0.36, 0.40, 0.41, 0.43, 0.44, 0.46, 0.47])
V3: np.array = np.array([2.76, 3.20, 3.55, 3.94, 4.3, 4.6, 5.0, 5.2, 6.1, 6.4, 7.1, 7.5])
omega3: np.array = np.array([465., 573., 648., 715., 805., 875., 895., 1015., 1200., 1253., 1410., 1530.])
R_vide = v_vide/i_vide
Veff_3 = I3*R_vide
deltaRvide = (deltaV*i_vide + deltaI*v_vide)/i_vide**2
deltaVeff3 = I3*deltaRvide + R_vide*deltaI

F_in2= np.array([50., 100., 25., 75., 125., 65., 85., 115., 35., 15.]) #en grammes ????
F_out2 = np.array([109., 210., 59., 180., 255., 151., 189., 233., 81., 39.]) #aussi
V_tam2 = 5.0
I_tam2 = 0.81
rpm2: np.array = np.array([910., 760., 660., 495., 408., 350., 310., 240., 180., 155. ])
F_in2 = np.sort(F_in2)
F_out2 = np.sort(F_out2)
P2 = V_tam2*I_tam2**2
deltaP2 = deltaV*I_tam2**2 + 2.*V_tam2*I_tam2*deltaI

F_out3= np.array([40., 59., 82., 105., 139., 156., 172., 196., 212., 228., 241., 256., 270.]) #en grammes ????
F_in3 = np.array([15., 25., 35., 50., 65., 75., 85., 100., 115., 125., 135., 150., 165.]) #aussi
V_tam3 = 5.0
I_tam3 = 1.15
rpm3 : np.array = np.array([828., 735., 620., 435., 400., 375., 310., 230., 200., 185., 130., 85., 70. ])

P3 = V_tam3*I_tam3**2
deltaP3 = deltaV*I_tam3**2 + 2.*V_tam3*I_tam3*deltaI
om2 = 2.*np.pi * rpm2/(60.)
om3 = 2.*np.pi * rpm3/(60.)
deltaom =2.*np.pi *  deltaRPM /60.
P_mec2 = 2 * 0.012 * np.pi * (F_out2-F_in2)*(9.81/1000.) * om2/(2.*np.pi)
P_mec3 = 2 * 0.012 * np.pi * (F_out3-F_in3)*(9.81/1000.)* om3/(2.*np.pi)

deltaF = 2.5
deltaP2 = 0.012 * (2.*deltaF*om2 + (F_out2-F_in2)*deltaom)*(9.81/1000.)/P2 + P_mec2*deltaP2/P2**2
deltaP3 = 0.012 * (2.*deltaF*om3 + (F_out3-F_in3)*deltaom) * (9.81/1000.)/P3 + P_mec3*deltaP3/P3**2

tau2 = 0.012*(F_out2-F_in2)
tau3 = 0.012*(F_out3-F_in3)

_, Veff_plot = plt.subplots(constrained_layout=True)

Veff_plot.errorbar(omega, V-Veff, xerr = deltaRPM, yerr=deltaVeff+deltaV, fmt='3', c='b', label=f'bipolar rotor')
coeffVeff = np.polyfit(omega, V-Veff, 1)
Veff_plot.plot(np.sort(omega), coeffVeff[0]*np.sort(omega) + coeffVeff[1], 'b--')
Veff_plot.errorbar(omega3, V3-Veff_3, xerr= deltaRPM, yerr=deltaVeff3 + deltaV, fmt='x', c='k', label=f'Tripolar rotor')
coeffVeff3 = np.polyfit(omega3, V3-Veff_3, 1)
Veff_plot.plot(omega3, coeffVeff3[0]*omega3 + coeffVeff3[1], 'k--')
Veff_plot.set_xlabel(r'RPM [1/min]')
Veff_plot.set_ylabel(r'$U_M$ [V]')
Veff_plot.grid(True)
Veff_plot.legend()


_, P_plot = plt.subplots(constrained_layout = True)

P_plot.errorbar(om2, P_mec2/P2, xerr = deltaRPM/(60.), yerr = deltaP2,capsize=5, fmt = 'D', label = f'Bipolar rotor')
P_plot.errorbar(om3, P_mec3/P3, xerr = deltaRPM/(60.), yerr = deltaP3,capsize=5, fmt='x', label = f'Tripolar rotor')
P_plot.set_xlabel(r'$\omega$ [rad/s]')
P_plot.set_ylabel(r'$\eta$')
P_plot.grid(True)
P_plot.legend()

_, torque = plt.subplots(constrained_layout=True)
torque.errorbar(om2, tau2, xerr=deltaom, yerr=0.012*deltaF, fmt='x', c='k', label=f'Bipolar rotor')
torque.errorbar(om3, tau3, xerr= deltaom, yerr=0.012*deltaF, fmt='3', c='b', label=f'Tripolar rotor')
coeff1 = np.polyfit(om2, tau2, 1)
coeff2 = np.polyfit(om3, tau3, 1)
torque.plot(om2, coeff1[0]*om2 + coeff1[1], 'k--')
torque.plot(om3, coeff2[0]*om3 + coeff2[1], 'b--')
torque.set_xlabel(r'$\omega$ [rad/s]')
torque.set_ylabel(r'$\tau$ [Nm]')
torque.grid(True)
torque.legend()

print(coeffVeff, coeffVeff3)


plt.show()
