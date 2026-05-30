# How to Generate the Fe-S EAM Potential for Molecular Dynamics Simulations

## Why You Need to Generate This Potential

In your research on steel with minimal sulfur content using molecular dynamics, you need an accurate interatomic potential that describes how iron and sulfur atoms interact. Public databases do not contain a ready‑to‑use Fe‑S potential file. However, the scientific literature—specifically the work of Belashchenko and colleagues in 2006 and 2007—provides all the necessary parameters and tabulated data to build the potential yourself. Generating the potential from these sources ensures that your simulations are based on a model validated for liquid Fe‑S alloys under high‑pressure, high‑temperature conditions relevant to planetary cores, which is exactly the system you are studying.

## How to Generate the Potential – Step by Step

### Step 1: Gather the Required Input Data from the Literature

You need three types of information:

- The **Fe‑Fe pair potential** – a table of interaction energies at distances from about 2 Å up to the cutoff radius (8.60 Å). This table is published in Belashchenko’s 2006 paper on liquid iron.
- The **Fe‑S and S‑S pair potentials**, the **embedding energy functions** for both elements, and the **electron density functions** – these are given in the 2007 paper by Belashchenko, Kuskov, and Ostrovski on Fe‑S solutions.
- The **cutoff radius** (8.60 Å) and the number of tabulation points for the potential file (typically 500 points each for embedding and radial functions).

### Step 2: Prepare a Computer Script

Write a short program in a language like Python, Fortran, or even a spreadsheet macro. This script will:

- Create arrays of distances (from zero to the cutoff) and electron densities (from zero to a chosen maximum).
- Calculate the electron density values for iron and sulfur at each distance using the exponential formulas provided in the 2007 paper.
- Calculate the embedding energy for iron and sulfur at each electron density value using the polynomial formulas from the same paper.
- Calculate the S‑S and Fe‑S pair potentials at each distance using the Lennard‑Jones forms given in the 2007 paper.
- Read the Fe‑Fe pair potential table from the 2006 paper and interpolate its values onto the same distance grid used for the other functions.

### Step 3: Assemble the Data into a LAMMPS‑Compatible File

The script must write the calculated numbers into a plain text file following the strict DYNAMO “setfl” format. This file must contain:

- A header with the number of elements (2) and their names (Fe, S).
- A line with the number of embedding table points, number of radial table points, and the cutoff distance.
- For each element (first Fe, then S):
  - A line with atomic number, mass, lattice constant, crystal structure, and three flags.
  - A block of embedding energy values, one per line.
  - A block of electron density values, one per line.
- Three blocks of pair potential values in this order: Fe‑Fe, Fe‑S, S‑S. Each block contains one value per distance point.

### Step 4: Validate the Generated Potential

Before running production simulations, test the potential file with a simple LAMMPS calculation:

- Create a small box of pure iron at 1820 K and zero pressure.
- Use the newly generated potential with the appropriate pair style.
- Check that the calculated density and pressure match known experimental values (density ~7.0 g/cm³, pressure near zero).
- If needed, repeat for a dilute Fe‑S mixture to verify the solution properties.

### Step 5: Use the Potential in Your Research

Once validated, you can use the potential file in your MD simulations of low‑sulfur steel. In your LAMMPS input script, simply specify:

- Pair style as “eam/alloy”.
- Pair coefficients pointing to your generated file and listing the two element names (Fe and S).

The potential will then correctly model the interactions for any mixture of iron and sulfur atoms in your system.

## Summary of the Workflow

**Collect parameters from papers → Write script to compute tables → Format tables into setfl file → Test in LAMMPS → Use in production simulations.**

By following this guide, you transform published analytical formulas and numerical tables into a working interatomic potential file that is ready for high‑performance MD simulations. This approach is standard in computational materials science when a pre‑made potential is not publicly available.