# Data du Tp H3 20/02/2025 Hugues Zaksak & Hugo Dutheil
#
import numpy as np
import matplotlib.pyplot as plt


params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

Temp_ambiante = 21 #[°C]
Pression_ambiante = 979 #[mB]

# temps de 30 gouttes sur 3 mesures

t_monte = np.array([
    np.array([11.220, 11.114, 11.977]), #1
    np.array([26.052, 27.403, 25.745]), #2
    np.array([7.416, 6.707, 6.714]), #3
    np.array([15.359, 15.133, 14.703]), #4
    np.array([8.689, 8.797, 8.979]), #5
    np.array([10.887, 10.381, 10.472]), #6
    np.array([11.385, 11.075, 11.137]), #7
    np.array([16.426, 16.547, 16.066]), #8
    np.array([8.321, 8.662, 8.517]), #9
    np.array([11.263, 11.507, 11.121]), #10
    np.array([10.107, 9.531, 9.992]), #11
    np.array([12.726, 12.534, 12.514]), #12
    np.array([16.705, 16.380, 16.319]), #13
    np.array([27.378, 25.433, 26.977]), #14
    np.array([9.876, 9.849, 9.828]), #15
    np.array([14.832, 14.421, 14.796]), #16
    np.array([16.275, 15.084, 16.226]), #17
    np.array([18.486, 20.086, 18.916]), #18,
    #SWITCH POLARITE
    np.array([12.180, 11.958, 12.499]), #19
    np.array([10.564, 10.133, 10.128]), #20
    np.array([11.011, 10.870, 11.281]), #21
    np.array([8.695, 8.619, 8.513]), #22
    np.array([7.660, 7.140, 7.407]), #23
    np.array([7.906, 7.756, 7.454]), #24
    np.array([10.765, 11.376, 11.044]), #25
    np.array([15.353, 15.091, 15.056]), #26
    np.array([23.443, 24.062,23.087]), #27
    np.array([23.006, 22.566, 22.555]), #28
    np.array([6.222, 6.373, 6.208]), #29
    np.array([25.539, 24.539, 25.381]), #30
])
t_desc = np.array([
    np.array([18.182, 18.406, 18.129]), #1
    np.array([6.379, 6.405, 6.189]), #2
    np.array([13.211, 12.606, 12.611]), #3
    np.array([10.616, 10.596, 10.250]), #4
    np.array([10.743, 10.206, 10.841]), #5
    np.array([18.916, 18.934, 19.788]), #6
    np.array([7.854, 7.684, 7.799]), #7
    np.array([14.983, 14.707, 15.267]), #8
    np.array([14.807, 14.713, 14.496]), #9
    np.array([12.478, 12.471, 12.843]), #10
    np.array([13.564, 13.272, 13.681]), #11
    np.array([18.038, 18.318, 18.008]), #12
    np.array([10.827, 10.804, 10.732]), #13
    np.array([7.689, 7.671, 7.321]), #14
    np.array([10.832, 10.231, 10.438]), #15
    np.array([9.151, 9.014, 8.842]), #16
    np.array([8.604, 8.636, 8.486]), #17
    np.array([14.241, 14.675, 14.564]), #18
    #SWITCH POLARITE
    np.array([17.732, 16.597, 17.131]), #19
    np.array([12.627, 12.152, 12.632]), #20
    np.array([9.758, 9.871, 9.984]), #21
    np.array([11.432, 10.691, 10.888]), #22
    np.array([9.844, 9.207, 9.503]), #23
    np.array([9.349, 9.444, 9.052]), #24
    np.array([12.759, 12.303, 12.636]), #25
    np.array([6.384, 6.162, 6.273]), #26
    np.array([7.908, 7.998, 7.727]), #27
    np.array([9.876, 10.090, 9.755]), #28
    np.array([7.614, 7.527, 7.749]), #29
    np.array([13.648, 12.934, 13.782]), #30
])

v1 = 0.001/np.apply_along_axis(func1d=np.mean, arr=t_desc, axis=1)
v2 = 0.001/np.apply_along_axis(func1d=np.mean, arr=t_monte, axis=1)

t_monte_tension = np.array([2.810, 3.262, 4.425, 7.647, 11.538, 29.940])
tensions = np.array([578., 518., 442., 348., 299., 247.])

#Estimation Visuelle du diametre d'une goutte ~3/4 de 1 graduation = 3/4 * 0.05 [mm]
est_vis = 3.*0.05/4000. #[m]

V = 575 #[V]
d = 0.006 #[m] = distance capa
eta = 1.855e-5
g = 9.81
delta_rho = 877. - 1.204
b = 8e-5
A = b/Pression_ambiante


r0 = np.sqrt(9.*eta*v1/(2.*delta_rho*g))
q0 = 6.*np.pi*eta*r0*(v1+v2)*d/V
q0 = np.sort(q0)*1e18
r = np.sqrt(r0**2 + A**2 /4.)- (A/2.)
q = q0/((1.+(A/r))**1.5)
q = np.sort(q)
charge, q_n = plt.subplots(constrained_layout=True)
q_n.set_xlabel(f'Drop number')
q_n.set_ylabel(r'$|q|$ [aC]')
q_n.scatter(np.arange(1,31), q, marker='+', s= 70)
total_x_range = 30
q_n.axhline(y=float(np.mean(q[:7])), xmin=(0)/total_x_range, xmax=(8)/total_x_range, c='r', linestyle='--', label=f'{np.round(np.mean(q[:7]),2)}')
q_n.axhline(y=float(np.mean(q[7:15])), xmin=(7)/total_x_range, xmax=(16)/total_x_range, c='g', linestyle='--', label=f'{np.round(np.mean(q[7:15]),2)}')
q_n.axhline(y=float(np.mean(q[15:24])), xmin=(15)/total_x_range, xmax=(25)/total_x_range, c='k', linestyle='--' ,label=f'{np.round(np.mean(q[15:24]),2)}')
q_n.axhline(y=float(np.mean(q[24:28])), xmin=(23)/total_x_range, xmax=(28)/total_x_range, c='c', linestyle='--', label=f'{np.round(np.mean(q[24:28]),2)}')
q_n.grid(True)
q_n.legend()

print(float(np.mean(q[:7])), float(np.mean(q[7:15])), float(np.mean(q[15:24])), float(np.mean(q[24:28])))
print(float(np.mean(q[:7]))- float(np.mean(q[7:15])), float(np.mean(q[7:15]))-float(np.mean(q[15:24])), float(np.mean(q[15:24]))-float(np.mean(q[24:28])))


e= 1.602e-19
q_e_ratio = q*1e-18 / e

# Plot histogram
plt.figure(figsize=(8, 5))
plt.hist(q_e_ratio, bins=10, edgecolor='black', alpha=0.75)

# Labels and title
plt.xlabel(r'$|q/e|$')
plt.ylabel('Number of Drops')
# Grid for readability
plt.grid(axis='y', linestyle='--', alpha=0.7)


q_wallah = 0.3204*1e-18
v3=0.001/t_monte_tension

r0 = np.sqrt(9.*eta*v3/(2.*delta_rho*g))
r = np.sqrt(r0**2 + A**2 /4.)- (A/2.)
q0_wallah = q_wallah*((1.+A/r)**1.5)
print(len(v3))
v4= ((np.ones_like(v3))*q0_wallah*(tensions/(6.*np.pi*r0*d*eta))) - v3
print("v4 = ", v4)
v4 = np.array([-3.25165709e-04, -2.67348769e-04, -1.56506001e-04, -7.72054402e-05, -2.94003336e-05,  4.97000554e-05])
print(v2)
qv0 = 6.*np.pi*eta*r0*(v3+v4)*d/tensions
print(f'comparaison q0', qv0, q0_wallah)
qv = qv0/((1.+(A/r))**1.5)
print(f'qv = ', qv)
r0 =  np.sqrt(9.*eta*np.abs(v4)/(2.*delta_rho*g))
r = np.sqrt(r0**2 + A**2 /4.)- (A/2.)
q_V_mean = np.round(np.mean(qv)*1e19,2)*1e-19
charge, q_V = plt.subplots(constrained_layout=True)
q_V.set_xlabel(f'U [V]')
q_V.set_ylabel(r'$|q_0|$ [aC]')
q_V.errorbar(tensions, qv, xerr=2, yerr=1.2e-19, marker='+', capsize=5)
q_V.axhline(y=q_V_mean, c='k', linestyle='--', label=f'mean = {q_V_mean}')
q_V.grid()
q_V.legend()
print(f'q_mean = ', np.mean(qv))
deltas = [np.abs(float(np.mean(q[:7]))-float(np.mean(q[7:15]))), np.abs(float(np.mean(q[7:15]))-float(np.mean(q[15:24]))), np.abs(float(np.mean(q[15:24]))- float(np.mean(q[24:28])))]
mean_step = float(np.mean(deltas))

print( "MEAN STEP : ", mean_step)
e_exp = np.mean(deltas)
q_e_ratio_exp = q / e_exp

plt.figure(figsize=(8, 5))
plt.hist(q_e_ratio_exp, bins=10, edgecolor='black', alpha=0.75)

# Labels and title
plt.xlabel(r'$|q/e_{exp}|$')
plt.ylabel('Number of Drops')
# Grid for readability
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
print('rayon theorique = ', r)
