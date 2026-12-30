# gyrb-ecoli-inhibitors
# In-silico identification and evaluation of potential DNA Gyrase B (GyrB) inhibitors against drug-resistant *E. coli*
10-day group internship project.

## Team
- Member 1 (GenBank / sequence analysis): Rameen Farooqi, Muhammad Hammad
- Member 2 (PubChem / AutoDock Vina docking): Madiha Arshad
- Member 3 (SwissADME / pkCSM / manuscript): Rabeeya Faraz
- Supervisor: Amina Abid
- Institution: Informatix Biolabs

## What we did
1. Member 1 retrieved *E. coli* gyrB sequences from NCBI GenBank, aligned them, and checked conservation of the ATP-binding pocket residues.
2. Member 2 selected compounds from PubChem and docked them into the GyrB ATP pocket with AutoDock Vina v1.2.7.
3. Member 3 checked drug-likeness and ADMET properties with SwissADME and pkCSM and coordinated the manuscript.

## Main docking result (Member 2 run)
- Novobiocin (reference / positive control): -7.55 kcal/mol
- Clorobiocin (redocking validation only, not a candidate): -8.19 kcal/mol
- Best candidate, luteolin: -8.90 kcal/mol
- 10 of the 14 docked candidates scored better than the novobiocin control.

Docking scores are a ranking inside this setup only. They are not measured binding affinities, and this is an in-silico study, so laboratory testing is still needed.

## Folder guide
- `docs/` - proposal, literature review, member task files
- `data/sequences/` - GenBank records and FASTA files, with accessions
- `data/compounds/` - compound table with PubChem CIDs and SMILES
- `src/` - scripts used by Members 1, 2 and 3
- `docking/` - receptor, prepared ligands, docked poses and Vina logs
- `results/` - final CSV / Excel result tables
- `figures/` - final figures used in the manuscript
- `manuscript/` - final manuscript draft and references
- `00_incoming/` - original files received from each member, before sorting

## Tools
NCBI GenBank, Biopython, PubChem, AutoDock Vina v1.2.7, PyMOL, SwissADME, pkCSM.
