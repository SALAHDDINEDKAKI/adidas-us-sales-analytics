import subprocess
import sys
from pathlib import Path

file_path = Path(__file__).resolve().parent

STEPS = [
    "01_data_cleaning.py",
    "02_load_to_sql.py",
    "03_eda.py",
    "04_visualize.py",
]

for step in STEPS:
    print(f"\n{'-' * 20}\n# Running {step}\n{'-' * 20}")
    # sys.executable = the Python of the active virtual environment
    result = subprocess.run([sys.executable, str(file_path / step)])
    if result.returncode != 0:
        print(f"\n{step} failed. Stopping here.")
        sys.exit(1)

print("\nAll steps finished successfully.")