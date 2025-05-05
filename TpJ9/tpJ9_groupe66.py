import numpy as np
import matplotlib.pyplot as plt

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)



def __main__() -> None:
    VO = np.array([2., 2.3, 2.5, 3., 3.2, 3.8, 4., 4.4, 4.8, 5.2, 5.8, 6.2, 6.6, 7.2, 7.6, 8.2, 8.6, 9., 9.6, 10.])/1000000. # mL -> m^3
    VH = np.array([3.8, 3.9, 5.2, 6.2, 7.4, 8., 9.2, 10., 11., 11.8, 12.8, 14., 14.4, 15.4, 16.4, 17.2, 18.2, 19., 20., 21.])/1000000. # mL -> m^3
    VH0 = VH[0]
    VO0 = VO[0]
    t = 30.*np.arange(0, len(VH))
    U = 11.16 # V
    I = 0.221 # A

    P = 962e2
    R = 8.31
    T = 22.+272.15
    FH = I*t[8:]*R*T/(2.*P*(VH[8:]-VH0))
    FO = I*t[8:]*R*T/(4.*P*(VO[8:]-VO0))
    print(t[-1], np.mean(FH[5:]), np.mean(FO[5:]))

    U_input = 2.1  # V
    I_input = 1.80 # A
    U_out = np.array([0.566, 0.526, 0.474, 0.405, 0.35, 0.341, 0.326, 0.310, 0.286, 0.269, 0.255, 0.231, 0.201, 0.176, 0.138, 0.122])


    I_out = np.array([0.11, 0.127, 0.152,0.191, 0.225, 0.233, 0.244, 0.257, 0.278, 0.295,0.309, 0.332, 0.363, 0.4, 0.434, 0.469])

    deltaV = 1./1000000.
    deltaU = 0.005
    deltaI = 0.005

    R = np.array([5., 4., 3., 2., 1.5, 1.375, 1.25, 1.125, 1.,0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125])


    VolFuite = .75*.25

    VolBF = 75. - 72.5
    UBF = 0.128
    IBF = 0.062

    VolBO = 70. - 68.
    UBO = 0.120
    IBO = 0.059

    I_out_sorted = np.sort(I_out)
    _, puissance = plt.subplots(constrained_layout=True)
    puissance.errorbar(I_out, U_out*I_out, xerr=deltaI, yerr=U_out*deltaI + I_out*deltaU, fmt='x', capsize=5)
    coeff_medium = np.polyfit(I_out, I_out*U_out, 2)
    puissance.plot(I_out_sorted, np.sum([coeff_medium[j] * [I_out_sorted**i for i in np.array([2, 1, 0])][j] for j in range(len(coeff_medium))] , axis=0))
    puissance.set_xlabel(r'I [A]')
    puissance.set_ylabel(r'P = U$\cdot$I [W]')
    puissance.grid(True)

    _, tension = plt.subplots(constrained_layout=True)
    tension.errorbar(I_out, U_out, xerr=deltaI, yerr=deltaU, fmt='x')
    tension.set_xlabel(r'I [A]')
    tension.set_ylabel(r'U [V]')
    tension.grid(True)

    # _, efficacite = plt.subplots(constrained_layout=True)
    # efficacite.scatter()

    U_input_big = 2.1
    I_input_big = 1.8

    U_out_big = np.array([0.795, 0.785, 0.768, 0.743, 0.734, 0.725, 0.716, 0.706, 0.689, 0.678, 0.663, 0.645, 0.615, 0.588, 0.517,    0.508, 0.597, 0.59, 0.575, 0.563, 0.553])
    I_out_big = np.array([0.156, 0.190, 0.247, 0.35, 0.461, 0.495, 0.543,0.592, 0.667, 0.740, 0.818, 0.919, 1.092, 1.252, 1.636,    1.602, 1.355, 1.409, 1.476, 1.52, 1.549])


    VolFuite_big = 40. - 38.


    Vol_big = 40. -30.
    U_big = 0.725
    I_big = 0.343



    I_out_big_sorted = np.sort(I_out_big)
    _, puissance_big = plt.subplots(constrained_layout=True)
    puissance_big.errorbar(I_out_big, U_out_big*I_out_big, xerr=deltaI, yerr=U_out_big*deltaI + I_out_big*deltaU, fmt='x', capsize=5)
    coeff_big = np.polyfit(I_out_big, I_out_big*U_out_big, 2)
    puissance_big.plot(I_out_big_sorted, np.sum([coeff_big[j] * [I_out_big_sorted**i for i in np.array([2, 1, 0])][j] for j in range(len(coeff_big))] , axis=0))
    puissance_big.set_xlabel(r'I [A]')
    puissance_big.set_ylabel(r'P = U$\cdot$I [W]')
    puissance_big.grid(True)
    

    _, tension2 = plt.subplots(constrained_layout=True)
    tension2.errorbar(I_out_big, U_out_big, xerr=deltaI, yerr=deltaU, fmt='x')
    tension2.set_xlabel(r'I [A]')
    tension2.set_ylabel(r'U [V]')
    tension2.grid(True)



    _, H2O2 = plt.subplots(constrained_layout=True)
    H2O2.errorbar(t, VH, yerr=deltaV, fmt='x', c='b', label=r'$H_2$')
    H2O2.errorbar(t, VO, yerr=deltaV, fmt='x', c='r', label=r'$O_2$')
    coeffO = np.polyfit(t, VO, 1)
    coeffH = np.polyfit(t, VH, 1)
    H2O2.plot(t, coeffH[0]*t + coeffH[1], 'b--', label='linear fit')
    H2O2.plot(t, coeffO[0]*t + coeffO[1], 'r--', label='linear fit')
    H2O2.set_xlabel('t [s]')
    H2O2.set_ylabel(r'Volume of gas $\mathrm{[m^3]}$')
    H2O2.grid(True)
    H2O2.legend()


    T_bonus = 25 + 272.15
    P_bonus = 962e2
    Vol_bonus = 2.5 - 47.5
    U_bonus = 1.9
    I_bonus = 1.81

    print('Coeff = ', coeff_medium, coeff_big)
    print(coeffO, coeffH)
    plt.show()
__main__()
