import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
plt.ion()

# Internuclear separation (distance between two H nuclei)
d = 1e-9  

# Define grid in spherical coordinates
phi = np.linspace(0, 2 * np.pi, 30)  # Azimuthal angle
theta = np.linspace(0, np.pi, 30)    # Polar angle
r = np.linspace(0, 1.5e-9, 20)      # Radial distance

# Create a 3D meshgrid for spherical coordinates
R, Theta, Phi = np.meshgrid(r, theta, phi, indexing='ij')

# Constants
z = 1  # Hydrogen nucleus charge
a0 = 5.29e-11  # Bohr radius
S = 0.6  # Approximate overlap integral for 1s orbitals in H2

def f (r_AB) :
    norm = np.apply_along_axis(np.linalg.norm, arr= np.array([R*np.cos(Theta)*np.sin(Phi)- r_AB[0], R*np.sin(Theta)*np.sin(Phi)- r_AB[1], R*np.cos(Phi)- r_AB[2]])/a0, axis=0)
    return (1./(np.pi*a0**3))*np.exp(norm)




RA = np.array([0,0,d/2])
RB = np.array([0,0,-d/2])
phi_A = f(RA)
phi_B = f(RB)
print("shape is ", phi_A.shape)
psy_p = phi_A + phi_B
psy_m = phi_A - phi_B
print("shape is ", psy_p.shape)
# Convert to Cartesian coordinates
X = R * np.sin(Theta) * np.cos(Phi)
Y = R * np.sin(Theta) * np.sin(Phi)
Z = R * np.cos(Theta)

# Compute distance from each nucleus
R_A = np.sqrt(X**2 + Y**2 + (Z - d/2)**2)  # Distance from nucleus A
R_B = np.sqrt(X**2 + Y**2 + (Z + d/2)**2)  # Distance from nucleus B

# Compute atomic orbitals at each nucleus

# Compute Molecular Orbitals using Hund-Mulliken coefficients

# Flatten arrays for plotting
X, Y, Z, psi_p = X.flatten(), Y.flatten(), Z.flatten(), psy_p.flatten()
X, Y, Z, psi_m = X.flatten(), Y.flatten(), Z.flatten(), psy_m.flatten()

# Plot bonding molecular orbital
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(121, projection='3d')
ax.scatter(X, Y, Z, c=psi_p, cmap='coolwarm', s=3, alpha=0.6)
ax.scatter(0, 0, -d/2, s=50, color='black')  # Nucleus A
ax.scatter(0, 0, d/2, s=50, color='black')   # Nucleus B
ax.set_title(r'$\psi_+$')

# Plot antibonding molecular orbital
ax2 = fig.add_subplot(122, projection='3d')
ax2.scatter(X, Y, Z, c=psi_m, cmap='coolwarm', s=3, alpha=0.6)
ax2.scatter(0, 0, -d/2, s=50, color='black')  # Nucleus A
ax2.scatter(0, 0, d/2, s=50, color='black')   # Nucleus B
ax2.set_title(r'$\psi_-$')

plt.show(block=True)
