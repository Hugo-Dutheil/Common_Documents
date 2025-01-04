from genericpath import isfile
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import math
import sys
import os

EXECUTABLE = "./main"
if(len(sys.argv) != 2) :
    print("Error (from python) : invalid input file given\n")
    sys.exit(1)

INPUT_FILE_NAME = sys.argv[1]
print(os.path.abspath(INPUT_FILE_NAME), os.path.isfile(os.path.abspath(INPUT_FILE_NAME)))
if (not os.path.isfile(os.path.abspath(INPUT_FILE_NAME))) or (not INPUT_FILE_NAME.endswith(".kk")):
    print("Error (from python) : given input is not a valid file\n")
    sys.exit(1)

print("Success!\n")

cmd = f"{EXECUTABLE} {INPUT_FILE_NAME}"
subprocess.run(cmd, shell=True)

with open('INFO_FILE.info') as f:
    lines = (line for line in f if not line.startswith('%'))
    INFO = np.loadtxt(lines, delimiter=',', skiprows=1)
print(INFO)

print("Hello, world!\n")



"""
import numpy as np
import subprocess
import matplotlib.pyplot as plt
import math
import pickle

plt.switch_backend('TkAgg')
fs = 25
params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)
executable = "./Exo4.exe"
input_filename = 'configuration.in.example'

npoints = np.logspace(np.log10(200), np.log10(10000), num=50)
for k in range(len(npoints)) :
    npoints[k] = math.floor(npoints[k])
print(npoints)
nsimul = len(npoints)

# Run simulations
inversedPoints = []
for points in range (len(npoints)) :
    inversedPoints.append(1/npoints[points])

alphabank = [1, 2]


paramstr = "N"
param = npoints
paramstralpha = "alpha"
paramalpha = alphabank


fig, midpoint_flux = plt.subplots(constrained_layout=True)
fig, r_T = plt.subplots(constrained_layout=True)
fig, conv_temp = plt.subplots(constrained_layout=True)
fig, conv_flux = plt.subplots(constrained_layout=True)


for j in range (len(alphabank)) :
    deltaT = []
    deltaFlux = []
    outputs = []
    outputs_heat = []

    for i in range(nsimul):
        output_file = f"{paramstr}={param[i]}_{paramstralpha}={paramalpha[j]}.out"
        outputs.append(output_file)
        outputs_heat.append(output_file+f"_heat.out")

        cmd = f"{executable} {input_filename} {paramstr}={param[i]:.15g} {paramstralpha}={paramalpha[j]:.15g} output={output_file}"


        print("Running command:", cmd)
        subprocess.run(cmd, shell=True)
        print('Done.')


    for i in range(nsimul):
        print(i)
        data = np.loadtxt(outputs[i])
        r = data[:,0]
        T = data[:,1]
        T_th = data[:,2]
        deltaT.append(abs(T[0] - T_th[0]))

        r_T.plot(r, T, label=f'Approximation with {npoints[i]} points')





        with open(outputs_heat[i], "rb") as f:
            data_heat = np.loadtxt(f)
            midpoint = data_heat[:,0]
            flux = data_heat[:,1]
            flux_th = data_heat[:,2]
            deltaFlux.append(abs(flux[0]-flux_th[0]))
            print(flux[0], flux_th[0])

        midpoint_flux.plot(midpoint, flux)


    if j == 0 :
        conv_flux.loglog(inversedPoints, deltaFlux, '.', c='b', label = f'Linear grid')
        conv_temp.loglog(inversedPoints, deltaT, c= 'b', label = f'Linear grid')

        OrderT = np.polyfit(np.log(inversedPoints), np.log(deltaT), 1)
        fitT = np.exp(OrderT[1])*np.exp(OrderT[0]*np.log(inversedPoints))
        conv_temp.loglog(inversedPoints, fitT, '--', label=f'fit with order {math.ceil(OrderT[0]*100)/100} curve')


        OrderFlux = np.polyfit(np.log(inversedPoints), np.log(deltaFlux), 1)
        fitFlux = np.exp(OrderFlux[1])*np.exp(OrderFlux[0]*np.log(inversedPoints))
        conv_flux.loglog(inversedPoints, fitFlux, '--', label=f'fit with order {math.ceil(OrderFlux[0]*100)/100} curve')

    if j == 1 :
        conv_flux.loglog(inversedPoints, deltaFlux,'.', c='k', label = f'Non -linear grid')
        conv_temp.loglog(inversedPoints, deltaT, c='k', label = f'Non-linear grid')


        OrderT2 = np.polyfit(np.log(inversedPoints), np.log(deltaT), 1)
        fitT2 = np.exp(OrderT2[1])*np.exp(OrderT2[0]*np.log(inversedPoints))
        conv_temp.loglog(inversedPoints, fitT2, '--', label=f'fit with order {math.ceil(OrderT2[0]*100)/100} curve')

        OrderFlux2 = np.polyfit(np.log(inversedPoints), np.log(deltaFlux), 1)
        fitFlux2 = np.exp(OrderFlux2[1])*np.exp(OrderFlux2[0]*np.log(inversedPoints))
        conv_flux.loglog(inversedPoints, fitFlux2, '--', label=f'fit with order {math.ceil(OrderFlux2[0]*100)/100} curve')









r_T.plot(r, T_th, 'rs--', label=f'Theoretical temperture')
r_T.set_title(f'Temperature (N={param[i]})')
r_T.set_xlabel("r [m]")
r_T.set_ylabel("Temperature [K]")
r_T.legend()

midpoint_flux.plot(midpoint, flux_th, 'rs--', label=f'Theoretical heat flux')
midpoint_flux.set_title(f'Flux (N={param[i]})')
midpoint_flux.set_xlabel("r [m]")
midpoint_flux.set_ylabel("Flux [W]")
midpoint_flux.legend()

conv_temp.set_title(f'Convergence of temperture')
conv_temp.set_xlabel("1/Number of points")
conv_temp.set_ylabel(r"$\mathrm{T - T_{th}}$ [K]")
conv_temp.grid(True)
conv_temp.legend()

conv_flux.set_title(f'Convergence of heat flux')
conv_flux.set_xlabel("1/Number of points")
conv_flux.set_ylabel(r"$\mathrm{J_Q - J_{Q \: th}}$ [K]")
conv_flux.grid(True)
conv_flux.legend()

plt.show()
"""
