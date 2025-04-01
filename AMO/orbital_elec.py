import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
plt.ion()

# Internuclear separation (distance between two H nuclei)
d = 1e-10  

# Define grid in spherical coordinates
phi = np.linspace(0, 2 * np.pi, 30)  # Azimuthal angle
theta = np.linspace(0, np.pi, 30)    # Polar angle
r = np.linspace(0, 1.5e-10, 20)      # Radial distance

# Create a 3D meshgrid for spherical coordinates
R, Theta, Phi = np.meshgrid(r, theta, phi, indexing='ij')

# Constants
z = 1  # Hydrogen nucleus charge
a0 = 5.29e-11  # Bohr radius
S = 0.6  # Approximate overlap integral for 1s orbitals in H2

# Define 1s wavefunction
def psi_1s(R):
    sigma = z * R / a0
    return (1.0 / np.sqrt(np.pi)) * (z / a0)**(3.0 / 2.0) * np.exp(-sigma)

# Convert to Cartesian coordinates
X = R * np.sin(Theta) * np.cos(Phi)
Y = R * np.sin(Theta) * np.sin(Phi)
Z = R * np.cos(Theta)

# Compute distance from each nucleus
R_A = np.sqrt(X**2 + Y**2 + (Z - d/2)**2)  # Distance from nucleus A
R_B = np.sqrt(X**2 + Y**2 + (Z + d/2)**2)  # Distance from nucleus B

# Compute atomic orbitals at each nucleus
psi_A = psi_1s(R_A)
psi_B = psi_1s(R_B)

# Compute Molecular Orbitals using Hund-Mulliken coefficients
psi_sigma = (1 / np.sqrt(2 * (1 + S))) * (psi_A + psi_B)   # Bonding MO
psi_sigma_star = (1 / np.sqrt(2 * (1 - S))) * (psi_A - psi_B)  # Antibonding MO

# Flatten arrays for plotting
X, Y, Z, psi_sigma = X.flatten(), Y.flatten(), Z.flatten(), psi_sigma.flatten()
X, Y, Z, psi_sigma_star = X.flatten(), Y.flatten(), Z.flatten(), psi_sigma_star.flatten()

# Plot bonding molecular orbital
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(121, projection='3d')
ax.scatter(X, Y, Z, c=psi_sigma, cmap='coolwarm', s=3, alpha=0.6)
ax.scatter(0, 0, -d/2, s=50, color='black')  # Nucleus A
ax.scatter(0, 0, d/2, s=50, color='black')   # Nucleus B
ax.set_title("Bonding Molecular Orbital (σ₁s)")

# Plot antibonding molecular orbital
ax2 = fig.add_subplot(122, projection='3d')
ax2.scatter(X, Y, Z, c=psi_sigma_star, cmap='coolwarm', s=3, alpha=0.6)
ax2.scatter(0, 0, -d/2, s=50, color='black')  # Nucleus A
ax2.scatter(0, 0, d/2, s=50, color='black')   # Nucleus B
ax2.set_title("Antibonding Molecular Orbital (σ*₁s)")

plt.show(block=True)
