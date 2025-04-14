import numpy as np
import matplotlib.pyplot as plt

angle_bi = -60. #degrees from vertical axis for bipolar
angle_tri = -110.

I_in: np.array = np.array([])
V_in: np.array = np.array([1., 2., ])
theta_max: float = 60
rpm_max = 930

#bipolaire
I: np.array = np.array([0.64, 0.69, 0.59, 0.49, 0.31, 0.23, 0.64, 0.67, 0.75, 0.76, 0.42, 0.54, ])
V: np.array = np.array([2.97, 3.68, 4.4, 3.85, 2.94, 2.50, 4.7, 4.95, 5.3, 5.2, 3.36, 4.0, ])
omega: np.array = np.array([681., 950., 1320., 1095., 550., 290., 1335., 1380., 1530., 1730., 770., 1120.])
v_sans = 1.38
i_sans = 1.58
R_ir = v_sans/i_sans
Veff = I*R_ir


#tripolaire
v_vide = 3.30
i_vide = 1.06
I3: np.array = np.array([0.32, 0.33, 0.34, 0.35, 0.36, 0.36, 0.40, 0.41, 0.43, 0.44, 0.46, 0.47])
V3: np.array = np.array([2.76, 3.20, 3.55, 3.94, 4.3, 4.6, 5.0, 5.2, 6.1, 6.4, 7.1, 7.5])
omega3: np.array = np.array([465., 573., 648., 715., 805., 875., 895., 1015., 1200., 1253., 1410., 1530.])
R_vide = v_vide/i_vide
Veff_3 = I*R_vide



F_in2= np.array([50., 100., 25., 75., 125., 65., 85., 115., 35., 15.]) #en grammes ????
F_out2 = np.array([109., 210., 59., 180., 255., 151., 189., 233., 81., 39.]) #aussi
V_tam2 = 5.0
I_tam2 = 0.81
rpm2: np.array = np.array([910., 760., 660., 495., 408., 350., 310., 240., 180., 155. ])
F_in2 = np.sort(F_in2)
F_out2 = np.sort(F_out2)

F_out3= np.array([40., 59., 82., 105., 139., 156., 172., 196., 212., 228., 241., 256., 270.]) #en grammes ????
F_in3 = np.array([15., 25., 35., 50., 65., 75., 85., 100., 115., 125., 135., 150., 165.]) #aussi
V_tam3 = 5.0
I_tam3 = 1.15
rpm3 : np.array = np.array([828., 735., 620., 435., 400., 375., 310., 230., 200., 185., 130., 85., 70. ])

P_mec2 = 2 * 0.012 * np.pi * (F_out2-F_in2) * rpm2
P_mec3 = 2 * 0.012 * np.pi * (F_out3-F_in3) * rpm3




_, Veff_plot = plt.subplots(constrained_layout=True)

Veff_plot.scatter(omega, Veff-V)


_, Veff3_plot = plt.subplots(constrained_layout=True)

Veff3_plot.scatter(omega3, Veff_3-V3)

_, P_2_plot = plt.subplots(constrained_layout = True)

P_2_plot = plt.scatter(rpm2, P_mec2)

_, P_3_plot = plt.subplots(constrained_layout = True)

P_3_plot = plt.scatter(rpm3, P_mec3)


plt.show()
