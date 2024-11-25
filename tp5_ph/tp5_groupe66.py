import numpy as np
import matplotlib.pyplot as plt

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

h1 = 363.
h2 = 390.
h3 = 231.

T1 = np.array([21.8, 21.8, 20.4, 19.9, 18.6, 17.1, 17.3, 16.1, 15.6, 14.7, 14.2, 12.8, 12.2, 11.3, 10.7, 10.2, 9.8,
    8.8, 8.4, 8.1, 7.6, 7., 6.4, 6.1, 5.7, 5.3, 4.7, 4.3, 3.9, 3.6, 3.4]) # = temp liquide 1 (gauche)
T2 = np.array([21.7, 22.7,23.5, 24.3, 25.4, 26.1, 26.8, 27.8, 28.7, 29.7, 30.4, 31.3, 32.3, 33.1, 33.6, 34.4, 35.1,
    35.8, 36.5, 37.1, 37.6, 38.2, 38.7, 39.3, 39.7, 40.2, 40.7, 41.1, 41.5, 42.1, 42.4]) # = temp liquide 2 (droite)
T3 = np.array([20., 20., 20., 20., 20., 20., 20., 20., 20., 20., 19., 19., 17., 17., 17., 17., 17.,
    17., 17., 17., 17., 17., 17., 17., 17., 17., 18., 18., 18., 18., 18.]) # = temp gaz gauche (pre compression)
T4 =np.array([23., 22., 22., 22., 23., 23., 24., 24., 24.,25., 25., 26., 26., 27., 27., 28., 28.,
    29., 29., 30., 30., 30., 30., 31., 31., 31., 32., 32., 32., 32., 33.]) # = temp gaz milieu (post compression et pre détendeur)
T5 = np.array([23., 26., 27., 28., 29., 31., 32., 33., 34., 35., 36., 37., 38., 39., 40., 41., 42.,
    43., 44., 45., 46., 47., 48., 48., 49., 49., 50., 51., 52., 52., 53.]) # = temp gaz droite (post détendeur)

P1 = np.array([4.6, 3.,3.1, 3.1, 3.15, 3.2, 3.2, 3.2, 3.2, 3.15, 3.1, 3.05, 2.95, 2.9, 2.8, 2.7, 2.65,
    2.6, 2.5, 2.5, 2.4, 2.4, 2.3, 2.3, 2.25, 2.2, 2.2, 2.15, 2.1, 2.1, 2.1])  # = pression du gaz 1 (gauche)
P2 = np.array([4.8, 7., 7.2, 7.6, 8., 8.2, 8.6, 8.7, 8.9, 9.2, 9.3, 9.6, 9.8, 10., 10.1, 10.2, 10.5,
    10.6, 10.8, 11., 11.2, 11.3, 11.5, 11.6, 11.8, 12., 12.1, 12.2, 12.3, 12.4, 12.5]) # = pression du gaz 2 (droite)

T1 += 273.15
T2 += 273.15
T3 += 273.15
T4 += 273.15
T5 += 273.15

print(len(T1), len(T2), len(T3), len(T4), len(T5), len(P1), len(P2))

V = 230.  # tension compresseur
I = .8  # courant compresseur

h1_inf = 370.
h2_inf = 395.
h3_inf = 234.

T1_inf = np.array([22.3, 21.2, 21.1, 20.8, 20.9, 20.7, 20.8, 20.2, 20.1, 20.2, 20.4, 20.5, 20.3, 20.1, 20.1, 20.,
    19.8, 19.9, 19.8, 19.7, 19.7, 19.3, 19.4, 19.3, 19.4, 19.3, 19.2, 18.9, 19.2, 19.2, 19.1])
T2_inf = np.array([23.3, 24.4, 25.4, 27.1, 27.7, 28.6, 29.6, 30.6, 31.6, 32.7, 33.4, 34.3, 35.3, 36.2, 36.9, 37.9,
    38.8, 39.5, 40.4, 41.2, 42., 42.6, 43.4, 44.3, 44.7, 45.7, 46.4, 46.8, 47.4, 48.1, 48.7])
T3_inf = np.array([31., 27., 27., 27., 27., 27., 27., 27., 28., 28., 28., 28., 28., 28., 28., 29., 29., 29., 29.,
    29., 29., 29., 30., 30., 30., 30., 30., 30., 30., 31., 31.])
T4_inf = np.array([20., 24., 23., 23., 23., 24., 24., 25., 26., 27., 27., 28., 29., 29., 30., 31., 31., 32., 33.,
    33., 34., 35., 35., 36., 36., 37., 37., 38., 38., 39., 39.])
T5_inf = np.array([29., 43., 46., 48., 50., 51., 52., 53., 54., 55., 56., 57., 57., 58., 59., 60., 60., 61., 62.,
    63., 63., 64., 65., 65., 66., 67., 68., 68., 69., 69., 70.])

P1_inf = np.array([4.8, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3,
    3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3, 3.3])
P2_inf = np.array([7.4, 8.4, 8.6, 8.8, 9., 9.2, 9.5, 9.7, 9.9, 10.2, 10.4, 10.7, 11., 11.2, 11.4, 11.7, 12., 12.2,
    12.4, 12.7, 13., 13.1, 13.4, 13.6, 13.9, 14.1, 14.3, 14.5, 14.7, 14.9, 15.])



T1_inf += 273.15
T2_inf += 273.15
T3_inf += 273.15
T4_inf += 273.15
T5_inf += 273.15

print(len(T1_inf), len(T2_inf), len(T3_inf), len(T4_inf), len(T5_inf), len(P1_inf), len(P2_inf))
V_inf = 230.
I_inf = .8

h1_hot = 369.
h2_hot = 400.
h3_hot = 230.


T1_hot = np.array([20.2, 19.1, 18.3, 17.4, 16.4, 15.7, 14.9, 14., 13.3, 12.6, 11.6, 11.3, 10.8, 9.9, 9.4, 9., 8.4, 7.9,
    7.5, 7.1, 6.7, 6.3, 5.7, 5.4, 4.9, 4.7, 4.2, 3.8, 3.4, 3.3, 3.])
T2_hot = np.array([24.3, 26.1, 27.4, 28.5, 29.5, 30.7, 31.8, 32.5, 33.4, 34.3, 35.1, 35.8, 36.6, 37.2, 38.1, 38.7, 39.4, 39.9,
    40.5, 41.1, 41.6, 42.1, 42.5, 43.1, 43.5, 43.9, 44.3, 44.7, 45.1, 45.5, 45.8])
T3_hot = np.array([41., 32., 30., 30., 29., 28., 28., 27., 26., 24., 25., 25., 25., 25., 25., 25., 24., 24.,
    24., 24., 24., 24., 24., 24., 24., 24., 25., 25., 25., 25., 25.])
T4_hot = np.array([24., 30., 27., 26., 26., 26., 26., 27., 27., 28., 29., 29., 29., 30., 30., 31., 31., 32.,
    32., 32., 33., 33., 33., 33., 33., 34., 34., 34., 34., 35., 35.])
T5_hot = np.array([45., 62., 63., 64., 64., 64., 64., 64., 65., 65., 65., 65., 65., 65., 65., 65., 66., 66.,
    66., 66., 66., 66., 67., 67., 67., 67., 67., 67., 68., 68., 68.])

P1_hot = np.array([3.4, 3.35, 3.3, 3.3, 3.3, 3.3, 3.2, 3.2, 3.1, 3., 2.95, 2.8, 2.8, 2.7, 2.65, 2.6, 2.5, 2.5,
    2.5, 2.4, 2.4, 2.35, 2.3, 2.3, 2.2, 2.2, 2.2, 2.2, 2.1, 2.1, 2.1])
P2_hot = np.array([9.3, 8.9, 9., 9.2, 9.4, 9.6, 9.9, 10.1, 10.3, 10.5, 10.7, 10.9, 11., 11.2, 11.4, 11.6, 11.9, 12.,
    12.2, 12.3, 12.5, 12.6, 12.8, 12.9, 13., 13.1, 13.2, 13.4, 13.5, 13.6, 13.7])

T1_hot += 273.15
T2_hot += 273.15
T3_hot += 273.15
T4_hot += 273.15
T5_hot += 273.15

print(len(T1_hot), len(T2_hot), len(T3_hot), len(T4_hot), len(T5_hot), len(P1_hot), len(P2_hot))

V_hot = 230.
I_hot = .8
t = np.arange(1,31)*60.
print(len(t))
W = V*I*t

Q = 5.* 4184. * abs(T2[0]-T2)
Q_inf = 5.* 4184. * abs(T2_inf[0]-T2_inf)
Q_hot = 5.* 4184. * abs(T2_hot[0]-T2_hot)

Qp = 5.* 4184. * abs(T1[0]-T1)
Qp_inf = 5.* 4184. * abs(T1_inf[0]-T1_inf)
Qp_hot = 5.* 4184. * abs(T1_hot[0]-T1_hot)

epsilon = Q[1:]/W
epsilon_inf = Q_inf[1:]/W
epsilon_hot = Q_hot[1:]/W

epsTh = T2 / (T2 - T1)
epsTh_inf = T2_inf / abs(T2_inf - T1_inf)
epsTh_hot = T2_hot / abs(T2_hot - T1_hot)

epsMax = (h2-h3)/(h2-h1)
epsMax_inf = (h2_inf -h3_inf)/(h2_inf -h1_inf)
epsMax_hot = (h2_hot -h3_hot)/(h2_hot -h1_hot)

print(epsilon[-1], epsilon_inf[-1], epsilon_hot[-1])
print(epsTh[-1], epsTh_inf[-1], epsTh_hot[-1])
print(epsMax, epsMax_inf, epsMax_hot)

chal, chaleurTrans = plt.subplots(constrained_layout = True)
chaleurTrans.scatter(t, Q[1:]/1000., marker = 'x', c='b', label=f'F-C')
chaleurTrans.scatter(t, Q_inf[1:]/1000., marker='D', c='r', label=f'I-H')
chaleurTrans.scatter(t, Q_hot[1:]/1000., marker='1', c='k', label=f'F-H')
chaleurTrans.scatter(t, W/1000., marker = '+', label=f'compressor\'s work')
chaleurTrans.set_xlabel(f't [s]')
chaleurTrans.set_ylabel(f'Q [kJ]')
chaleurTrans.grid(True)
chaleurTrans.legend()

chal, chaleurPrise = plt.subplots(constrained_layout = True)
chaleurPrise.scatter(t, Qp[1:]/1000., marker = 'x', c='b', label=f'F-C')
chaleurPrise.scatter(t, Qp_inf[1:]/1000., marker='D', c='r', label=f'I-H')
chaleurPrise.scatter(t, Qp_hot[1:]/1000., marker='1', c='k', label=f'F-H')
chaleurPrise.scatter(t, W/1000., marker = '+', label=f'compressor\'s work')
chaleurPrise.set_xlabel(f't [s]')
chaleurPrise.set_ylabel(f'Q [kJ]')
chaleurPrise.grid(True)
chaleurPrise.legend()

perteE = 5.* 4184. * (T2[1:] + T1[1:]) -  5.* 4184. * (T2[0] + T1[0])

chal, perteEner = plt.subplots(constrained_layout = True)
perteEner.scatter(t, perteE/1000., marker = 'x', c='b')
perteEner.set_xlabel(f't [s]')
perteEner.set_ylabel(r'$\mathrm{E - E_0 - W}$ [kJ]')
perteEner.grid(True)
plt.show()
