Important Notes

- The Fe-Fe pair potential table is embedded directly in the script as copied from your message.
- The low‑density branch for S embedding is omitted because at lunar core conditions (dense liquid) the electron density ρ will be well above the threshold. If you need absolute accuracy for very low densities, add the continuity condition.
- The script uses linear interpolation for Fe-Fe. The original paper likely used splines, but linear is acceptable for LAMMPS tables.
- The cutoff is 8.60 Å as in the paper.

Run the script now to generate your potential file.
python3 generate_FeS_eam.py

The script will produce FeS_Belashchenko2007.eam.alloy