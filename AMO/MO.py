
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

plt.ion()

d = 1e-10  # Distance between nuclei

# Define grid in spherical coordinates
phi = np.linspace(0, 2 * np.pi, 30)  # Azimuthal angle
theta = np.linspace(0, np.pi, 30)    # Polar angle
r = np.linspace(0, 1e-10, 10)        # Radial distance

# Create 3D meshgrid for spherical coordinates
R, Theta, Phi = np.meshgrid(r, theta, phi, indexing='ij')

# Shifted coordinate system for the second nucleus
R2 = R
Theta2 = Theta
Phi2 = Phi

# Constants
z = 1  # Hydrogen nucleus charge
a0 = 5.29e-11  # Bohr radius

# Define the hydrogen 1s wavefunction
def psi_1s(R):
    sigma = z * R / a0
    return (1.0 / np.sqrt(np.pi)) * (z / a0)**(3.0 / 2.0) * np.exp(-sigma)

# Compute atomic orbitals centered at nuclei A and B
psi_A = psi_1s(R)                      # Centered at nucleus A (0,0,0)
psi_B = psi_1s(np.sqrt(R**2 + d**2))    # Centered at nucleus B (0,0,d)

# Approximate the overlap integral S (for normalization)
S = np.sum(psi_A * psi_B) / np.sum(psi_A**2)  

# Compute Molecular Orbitals
psi_sigma_g = (psi_A + psi_B) / np.sqrt(2 * (1 + S))  # Bonding MO (gerade)
psi_sigma_u = (psi_A - psi_B) / np.sqrt(2 * (1 - S))  # Antibonding MO (ungerade)

# Convert spherical to Cartesian coordinates (for nucleus A)
X = R * np.sin(Theta) * np.cos(Phi)
Y = R * np.sin(Theta) * np.sin(Phi)
Z = R * np.cos(Theta)

# Convert spherical to Cartesian coordinates (for nucleus B)
X2 = R2 * np.sin(Theta2) * np.cos(Phi2)
Y2 = R2 * np.sin(Theta2) * np.sin(Phi2)
Z2 = d + R2 * np.cos(Theta2)  # Shift nucleus B along the z-axis

# Flatten arrays for plotting
X, Y, Z, psi_sigma_g = X.flatten(), Y.flatten(), Z.flatten(), psi_sigma_g.flatten()
X2, Y2, Z2, psi_sigma_u = X2.flatten(), Y2.flatten(), Z2.flatten(), psi_sigma_u.flatten()

# Plotting
fig = plt.figure(figsize=(12, 6))

# Plot Bonding MO (σ_g)
ax1 = fig.add_subplot(121, projection='3d')
ax1.scatter(X, Y, Z, c=psi_sigma_g, cmap='jet', s=5, alpha=0.6)
ax1.scatter(0, 0, -d/2., s=50, color="black")  # Nucleus A
ax1.scatter(0, 0, d/2., s=50, color="black")  # Nucleus B
ax1.set_title("Bonding MO (σ_g)")

# Plot Antibonding MO (σ_u*)
ax2 = fig.add_subplot(122, projection='3d')
ax2.scatter(X2, Y2, Z2, c=psi_sigma_u, cmap='coolwarm', s=5, alpha=0.6)
ax2.scatter(0, 0, 0, s=50, color="black")  # Nucleus A
ax2.scatter(0, 0, d, s=50, color="black")  # Nucleus B
ax2.set_title("Antibonding MO (σ_u*)")

plt.show(block=True)
