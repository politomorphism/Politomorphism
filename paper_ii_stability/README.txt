Paper II | Reproduction guide
Extract the ZIP. Open the extracted folder in VS Code, then open a PowerShell terminal.

python stability.py

If libraries are missing, use Python 3.11 and run the following first.

python -m pip install -r requirements.txt

The script recreates results.json and figure.png in its own folder. The JSON file
contains the number of admissible random draws, maximum derivative error and
ten equilibrium checks. Table 2 uses the five rows with u = 0. The figure uses
a dense grid for panel A and four simulated paths for panel B. Only synthetic
inputs are used. Run Python with assertions enabled. Keep the original ZIP as
a reference for comparing the results. Small floating-point differences are possible.

Random checks use seed 20261209, 1,000 draws of a 3 by 4 coefficient array
uniform on [-0.45,0.45], followed by subtraction of 0.35 from column index 1.
For each draw one state is sampled uniformly on the cube. All eight corners
are checked separately. Two draws satisfied invariance. This frequency is
specific to the sampling scheme and has no empirical political interpretation.
