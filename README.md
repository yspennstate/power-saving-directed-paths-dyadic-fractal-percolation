# A power saving for directed paths in planar dyadic fractal percolation

Yitzchak Shmalo

In planar dyadic fractal percolation with retention probability p < 1, let L_n be the largest number of retained depth-n squares met by an up-right lattice path between opposite corners. Ganguly, Ginsburg and Jing proved that L_n is at most 2^n exp(-cn/log n) with probability at least 1 - exp(-c'n^10) and predicted that the saving is in fact a power of 2^n. We prove that there is delta = delta(p) > 0 with L_n at most 2^((1-delta)n) with probability at least 1 - 2^(-n) for all large n; at p = 3/4 one may take delta = 1/(184 * 2^46). The proof works across a sparse sequence of scales: a path that changes direction loses weight by convexity, and a path that keeps its direction crosses a square with no retained descendants. We also show that the bound of Ganguly, Ginsburg and Jing already implies a power saving with an inexplicit exponent, by comparing blocks of levels.

## Files

- `power-saving-directed-paths-dyadic-fractal-percolation.tex`, [`power-saving-directed-paths-dyadic-fractal-percolation.pdf`](power-saving-directed-paths-dyadic-fractal-percolation.pdf): the paper. The bibliography is inside the .tex; it compiles with pdflatex run twice.
- `check_constants.py`: checks the numerical constants of the proof in exact integer and rational arithmetic (Python 3, standard library only). Run `python check_constants.py`; it prints each check and ends with `ALL PASS`.
- `CHECK.log`: the output of that run.

Archived on Zenodo: https://doi.org/10.5281/zenodo.25140631

Current version on Zenodo: https://doi.org/10.5281/zenodo.25164881
