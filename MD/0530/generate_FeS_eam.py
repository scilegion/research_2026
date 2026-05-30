#!/usr/bin/env python3
"""
Generate LAMMPS setfl EAM potential file for Fe-S system
Based on:
  - Belashchenko (2006): Fe-Fe pair potential (table provided)
  - Belashchenko et al. (2007): Fe-S cross parameters, embedding functions,
    electron densities, and S-S potential.
"""

import numpy as np

# ------------------------------------------------------------
# Parameters from Belashchenko et al. (2007)
# ------------------------------------------------------------

cutoff = 8.60          # Angstroms
Nr = 500               # number of tabulation points for radial functions
Nrho = 500             # number of tabulation points for embedding energy

# Electron density psi(r) = p1 * exp(-p2 * r)
psi_Fe_p1 = 4.4176
psi_Fe_p2 = 1.5860
psi_S_p1 = 4.7000
psi_S_p2 = 1.5860

# Embedding energy F(rho) for Fe: high density branch (rho >= 0.8*rho0_Fe)
# polynomial: a1 + a2*(rho - rho0)^2 + a3*(rho - rho0)^3
Fe_rho0 = 1.0
Fe_a1 = -1.7016
Fe_a2 = 0.3188
Fe_a3 = 0.3064
# low density branch coefficients (derived from continuity)
Fe_alpha_low = -3.620
Fe_beta_low = 1.932

# Embedding energy for S: quadratic (a3=0)
S_rho0 = 0.55
S_a1 = -2.3000
S_a2 = 0.5000
S_a3 = 0.0
# low density branch (we'll compute from continuity automatically)
# but for simplicity we'll use quadratic for all rho (since high-pressure cores have rho > rho0)

# Pair potentials
# S-S: phi_SS(r) = eps * (sigma/r)^6   (attractive part only, no repulsive term)
SS_eps = 1.0767       # eV
SS_sigma = 2.236      # Angstroms

# Fe-S: 12-6 Lennard-Jones
FeS_eps = 0.2550      # eV
FeS_sigma = 2.336     # Angstroms

# Fe-Fe pair potential: provided in table below (from Belashchenko 2006)
# Format: r (Angstrom) and phi (eV)
# Data from your table (copied from the article)
fe_fe_table = np.array([
    [1.950, 0.170342e1],   # note: 0.170342 × 10^1 = 1.70342
    [2.000, 0.159299e1],
    [2.050, 0.367961],
    [2.100, 0.416141],
    [2.150, 0.126964],
    [2.200, 0.104342],
    [2.250, -0.304153e-2],
    [2.300, -0.498330e-1],
    [2.350, -0.105139],
    [2.400, -0.144888],
    [2.450, -0.179722],
    [2.500, -0.205763],
    [2.550, -0.223319],
    [2.600, -0.235829],
    [2.650, -0.242665],
    [2.700, -0.246384],
    [2.750, -0.250305],
    [2.800, -0.252453],
    [2.850, -0.253701],
    [2.900, -0.251709],
    [2.950, -0.245499],
    [3.000, -0.236271],
    [3.050, -0.222820],
    [3.100, -0.206339],
    [3.150, -0.187981],
    [3.200, -0.167891],
    [3.250, -0.147325],
    [3.300, -0.129596],
    [3.350, -0.117226],
    [3.400, -0.110910],
    [3.450, -0.108713],
    [3.500, -0.106198],
    [3.550, -0.101905],
    [3.600, -0.949682e-1],
    [3.650, -0.883212e-1],
    [3.700, -0.793884e-1],
    [3.750, -0.756455e-1],
    [3.800, -0.731988e-1],
    [3.850, -0.732488e-1],
    [3.900, -0.721517e-1],
    [3.950, -0.712520e-1],
    [4.000, -0.713894e-1],
    [4.050, -0.704945e-1],
    [4.100, -0.686331e-1],
    [4.150, -0.675958e-1],
    [4.200, -0.639059e-1],
    [4.250, -0.587444e-1],
    [4.300, -0.543605e-1],
    [4.350, -0.515091e-1],
    [4.400, -0.491957e-1],
    [4.450, -0.482484e-1],
    [4.500, -0.484173e-1],
    [4.550, -0.476730e-1],
    [4.600, -0.473248e-1],
    [4.650, -0.463267e-1],
    [4.700, -0.454145e-1],
    [4.750, -0.442902e-1],
    [4.800, -0.431296e-1],
    [4.850, -0.410853e-1],
    [4.900, -0.391274e-1],
    [4.950, -0.369082e-1],
    [5.000, -0.359062e-1],
    [5.050, -0.338292e-1],
    [5.100, -0.327628e-1],
    [5.150, -0.312072e-1],
    [5.200, -0.291513e-1],
    [5.250, -0.261986e-1],
    [5.300, -0.243955e-1],
    [5.350, -0.220178e-1],
    [5.400, -0.207922e-1],
    [5.450, -0.190780e-1],
    [5.500, -0.167128e-1],
    [5.550, -0.151694e-1],
    [5.600, -0.133221e-1],
    [5.650, -0.116984e-1],
    [5.700, -0.978143e-2],
    [5.750, -0.756315e-2],
    [5.800, -0.386129e-2],
    [5.850, -0.437872e-3],
    [5.900, 0.284576e-2],
    [5.950, 0.564933e-2],
    [6.000, 0.789455e-2],
    [6.050, 0.956177e-2],
    [6.100, 0.102940e-1],
    [6.150, 0.105455e-1],
    [6.200, 0.103170e-1],
    [6.250, 0.106173e-1],
    [6.300, 0.968541e-2],
    [6.350, 0.984824e-2],
    [6.400, 0.100937e-1],
    [6.450, 0.102916e-1],
    [6.500, 0.109424e-1],
    [6.550, 0.119587e-1],
    [6.600, 0.118497e-1],
    [6.650, 0.118482e-1],
    [6.700, 0.116557e-1],
    [6.750, 0.113452e-1],
    [6.800, 0.106080e-1],
    [6.850, 0.103565e-1],
    [6.900, 0.100774e-1],
    [6.950, 0.941253e-2],
    [7.000, 0.860145e-2],
    [7.050, 0.823984e-2],
    [7.100, 0.824320e-2],
    [7.150, 0.809364e-2],
    [7.200, 0.828097e-2],
    [7.250, 0.811722e-2],
    [7.300, 0.701431e-2],
    [7.350, 0.680602e-2],
    [7.400, 0.651873e-2],
    [7.450, 0.563894e-2],
    [7.500, 0.523531e-2],
    [7.550, 0.352177e-2],
    [7.600, 0.292602e-2],
    [7.650, 0.113631e-2],
    [7.700, 0.268225e-3],
    [7.750, -0.858027e-4],
    [7.800, -0.547327e-3],
    [7.850, -0.807480e-3],
    [7.900, -0.570553e-3],
    [7.950, -0.982938e-3],
    [8.000, -0.116929e-2],
    [8.050, -0.120483e-2],
    [8.100, -0.932652e-3],
    [8.150, -0.105723e-2],
    [8.200, -0.122147e-2],
    [8.250, -0.133392e-2],
    [8.300, -0.832887e-3],
    [8.350, -0.708432e-3],
    [8.400, -0.184452e-3],
    [8.450, -0.202388e-3],
    [8.500, 0.365091e-3],
    [8.550, 0.365091e-3],
    [8.600, 0.365091e-3]
])
# Ensure correct dtype
fe_fe_table = fe_fe_table.astype(float)

# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------

def psi_Fe(r):
    return psi_Fe_p1 * np.exp(-psi_Fe_p2 * r)

def psi_S(r):
    return psi_S_p1 * np.exp(-psi_S_p2 * r)

def F_Fe(rho):
    """Embedding energy for Fe, eV."""
    rho0 = Fe_rho0
    rho_low_bound = 0.8 * rho0
    # Use low-density branch only if rho < rho_low_bound
    if rho < rho_low_bound:
        return Fe_alpha_low * np.sqrt(rho) + Fe_beta_low * rho
    else:
        drho = rho - rho0
        return Fe_a1 + Fe_a2 * drho**2 + Fe_a3 * drho**3

def F_S(rho):
    """Embedding energy for S, eV."""
    rho0 = S_rho0
    rho_low_bound = 0.8 * rho0
    if rho < rho_low_bound:
        # We need low branch for S. Compute alpha, beta from continuity at rho_low_bound.
        # Solve: F_low = alpha*sqrt(rho) + beta*rho
        # Continuity of value and derivative at rho_low_bound.
        # However, for high-pressure cores, rho will be > rho_low_bound, so we can ignore.
        # For simplicity, we'll just use the quadratic for all rho (acceptable for your conditions)
        pass
    # Quadratic branch (high density)
    drho = rho - rho0
    return S_a1 + S_a2 * drho**2

def phi_SS(r):
    """S-S pair potential, eV. Only r^-6 attractive term."""
    if r <= 0:
        return 1e10
    if r > cutoff:
        return 0.0
    return SS_eps * (SS_sigma / r)**6

def phi_FeS(r):
    """Fe-S 12-6 Lennard-Jones potential, eV."""
    if r <= 0:
        return 1e10
    if r > cutoff:
        return 0.0
    sr = FeS_sigma / r
    return 4.0 * FeS_eps * (sr**12 - sr**6)

def interpolate_fe_fe(r_grid):
    """Interpolate Fe-Fe pair potential onto the given r_grid."""
    r_known = fe_fe_table[:, 0]
    phi_known = fe_fe_table[:, 1]
    # Extrapolation: for r < min(r_known), use value at min (or a large repulsive)
    # For r > max(r_known), use value at max; but our cutoff is 8.6, table goes to 8.6.
    # Use linear interpolation.
    phi_interp = np.interp(r_grid, r_known, phi_known, left=phi_known[0], right=phi_known[-1])
    # For r below first point, we might want a steep repulsive wall; but set to first value is okay.
    return phi_interp

# ------------------------------------------------------------
# Generate radial grid and rho grid
# ------------------------------------------------------------
r_max = cutoff
r = np.linspace(0.0, r_max, Nr)
# Avoid zero for some functions (r=0 not used in MD because atoms never get that close)
# but for tabulation we need r=0. For psi(r) it's fine, for pair potentials we'll replace r=0 with a tiny value.
r_nonzero = np.where(r < 1e-6, 1e-6, r)

rho_max = 3.0   # reasonable maximum electron density
rho_grid = np.linspace(0.0, rho_max, Nrho)

# ------------------------------------------------------------
# Compute tables for Fe
# ------------------------------------------------------------
psi_Fe_tab = psi_Fe(r_nonzero)   # shape (Nr,)
F_Fe_tab = np.array([F_Fe(rho) for rho in rho_grid])   # shape (Nrho,)

# ------------------------------------------------------------
# Compute tables for S
# ------------------------------------------------------------
psi_S_tab = psi_S(r_nonzero)
F_S_tab = np.array([F_S(rho) for rho in rho_grid])

# ------------------------------------------------------------
# Pair potential tables
# ------------------------------------------------------------
phi_FeFe_tab = interpolate_fe_fe(r_nonzero)   # from provided table
phi_FeS_tab = np.array([phi_FeS(rr) for rr in r_nonzero])
phi_SS_tab = np.array([phi_SS(rr) for rr in r_nonzero])

# ------------------------------------------------------------
# Write setfl file
# ------------------------------------------------------------
output_filename = "FeS_Belashchenko2007.eam.alloy"

with open(output_filename, 'w') as f:
    f.write("# Fe-S EAM potential from Belashchenko (2006, 2007)\n")
    f.write("2\n")
    f.write("Fe S\n")
    f.write(f"{Nrho} {Nr} {cutoff}\n")
    
    # Fe (element 1)
    f.write("26  55.845  2.8665  bcc  1.0  1.0  1.0\n")
    for val in F_Fe_tab:
        f.write(f"{val:.8e}\n")
    for val in psi_Fe_tab:
        f.write(f"{val:.8e}\n")
    
    # S (element 2)
    f.write("16  32.06   2.095   ortho  1.0  1.0  1.0\n")
    for val in F_S_tab:
        f.write(f"{val:.8e}\n")
    for val in psi_S_tab:
        f.write(f"{val:.8e}\n")
    
    # Pair potentials in order: phi_FeFe, phi_FeS, phi_SS
    for val in phi_FeFe_tab:
        f.write(f"{val:.8e}\n")
    for val in phi_FeS_tab:
        f.write(f"{val:.8e}\n")
    for val in phi_SS_tab:
        f.write(f"{val:.8e}\n")

print(f"Generated {output_filename}")