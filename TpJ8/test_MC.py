import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

params = {'legend.fontsize': 'XX-large',
          'axes.labelsize': 'XX-large',
          'axes.titlesize':'XX-large',
          'xtick.labelsize':'XX-large',
          'ytick.labelsize':'XX-large'}
plt.rcParams.update(params)

hits = np.array([12989., 10278., 10042., 10013]) #uncertainty sqrt(n)
time = ([567.25, 336.64, 213.72, 146.98])
currents = np.array([280., 380., 630., 920.])*1e-12 #pA uncertainty 10pA
heights = np.array([920., 930., 940., 945.1]) #mm
hitspertime = hits/time

orderCIC = np.polyfit(heights[-2:], 1/currents[-2:], deg=1)
orderCF = np.polyfit(heights[-2:], 1/hitspertime[-2:],1)


# Example data (replace with actual values)
inv_currents = 1./currents  # Measured inverse currents (1/I)
incert_currents = 1e-11/currents**2  # Uncertainty in 1/I

num_simulations = 10000  # Number of Monte Carlo simulations

mc_samples = np.random.normal(loc=inv_currents, scale=incert_currents, size=(num_simulations, len(inv_currents)))

# Compute statistics
mean_inv_current = np.mean(mc_samples, axis=0)  # Mean of inverse current
std_inv_current = np.std(mc_samples, axis=0)    # Standard deviation (uncertainty)
# Define a function to fit (polynomial to avoid shifting issues)
def model_func(h, a, b, c):
    return a * h**2 + b * h + c  # Quadratic model

# Perform the initial curve fit on the original data
popt, pcov = curve_fit(model_func, heights, inv_currents)
print("hehe ", orderCF, orderCIC)
# Generate future height values to predict
future_heights = np.array([945, 950, 955, 956, 956, 960])  # Future heights
all_predictions = []
plt.figure()
plt.plot(np.linspace(0, 1000, 100), model_func(np.linspace(0,1000, 100), *popt))
plt.show()
# Monte Carlo resampling for uncertainty propagation
for _ in range(num_simulations):
    perturbed_inv_currents = np.random.normal(inv_currents, incert_currents)  # Perturb data
    perturbed_popt, _ = curve_fit(model_func, heights, perturbed_inv_currents, p0=popt)  # Fit perturbed data
    all_predictions.append(model_func(future_heights, *perturbed_popt))  # Store predicted values

all_predictions = np.array(all_predictions)

# Compute mean and standard deviation for predicted values
mean_predictions = np.mean(all_predictions, axis=0)
std_predictions = np.std(all_predictions, axis=0)
print(f'std pred = ', std_predictions)
# Plot measured data and uncertainty
plt.figure(figsize=(8, 5))
plt.errorbar(heights, inv_currents, yerr=incert_currents, fmt='x', color='b', alpha=0.5, label="Measurements")

# Plot the best-fit curve for measured data
fitted_heights = np.linspace(min(heights), max(future_heights), 100)
plt.plot(fitted_heights, model_func(fitted_heights, *popt), 'g-', label="Best-Fit Model")

print(f'fit quadratic CIC = ', *popt)

plt.fill_between(future_heights, mean_predictions - std_predictions, 
                 mean_predictions + std_predictions, color='r', alpha=0.3, label="Predicted Uncertainty (1σ)")

plt.fill_between(heights, mean_inv_current - std_inv_current, 
                 mean_inv_current + std_inv_current, color='b', alpha=0.3, label="Interpolated uncertainty (1σ)")
plt.axhline(y = 0, c='k', linestyle='--')
plt.plot(future_heights, model_func(future_heights, 0, orderCIC[0], orderCIC[1]), 'r-.', label=f'linear extrapolation from last 2 points')

plt.xlabel("Water height [mm]")
plt.ylabel(r'$\mathrm{1/I ~ [A^{-1}]}$')
plt.legend()
plt.grid()



###########################################
######## hits per time calc ###############
###########################################



inv_hpt = 1./hitspertime

hits = np.array(hits)
time = np.array(time)
delta_t = .01
delta_hits = np.sqrt(hits)
incert_hpt = (delta_t*hits + delta_hits*time)/hits**2


mc_samples = np.random.normal(loc=inv_hpt, scale=incert_hpt, size=(num_simulations, len(inv_hpt)))

# Compute statistics
mean_inv_hpt = np.mean(mc_samples, axis=0)  # Mean of inverse current
std_inv_hpt = np.std(mc_samples, axis=0)    # Standard deviation (uncertainty)

# Perform the initial curve fit on the original data
popt, pcov = curve_fit(model_func, heights, inv_hpt)

# Generate future height values to predict
all_predictions = []

# Monte Carlo resampling for uncertainty propagation
for _ in range(num_simulations):
    perturbed_inv_hpt = np.random.normal(inv_hpt, incert_hpt)  # Perturb data
    perturbed_popt, _ = curve_fit(model_func, heights, perturbed_inv_hpt, p0=popt)  # Fit perturbed data
    all_predictions.append(model_func(future_heights, *perturbed_popt))  # Store predicted values

all_predictions = np.array(all_predictions)

# Compute mean and standard deviation for predicted values
mean_predictions = np.mean(all_predictions, axis=0)
std_predictions = np.std(all_predictions, axis=0)
plt.figure(figsize=(8, 5))
plt.errorbar(heights, inv_hpt, yerr=incert_hpt, fmt='x', color='b', label="Measurements")

# Plot the best-fit curve for measured data
fitted_heights = np.linspace(min(heights), max(future_heights), 100)
plt.plot(fitted_heights, model_func(fitted_heights, *popt), 'g-', label="Best-Fit Model")

plt.fill_between(future_heights, mean_predictions - std_predictions, 
                 mean_predictions + std_predictions, color='r', alpha=0.3, label="Predicted Uncertainty (1σ)")

plt.fill_between(heights, mean_inv_hpt - std_inv_hpt, 
                 mean_inv_hpt + std_inv_hpt, color='b', alpha=0.3, label="Interpolated uncertainty (1σ)")
plt.axhline(y = 0, c='k', linestyle='--')
plt.plot(future_heights, model_func(future_heights, 0, orderCF[0], orderCF[1]), 'r-.', label=f'linear extrapolation from last 2 points')

plt.xlabel("Water height [mm]")
plt.ylabel("t/hits [s]")
plt.legend()
plt.grid()

print(f'coeff fit quad CF = ', *popt)
plt.show()
