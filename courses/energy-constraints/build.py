"""Preview this module with the same selection and links as the workbook."""
from pathlib import Path
import subprocess
import sys


def main():
    module = Path(__file__).resolve().parent
    helper = module.parents[1] / 'scripts/build-modeling.py'
    subprocess.run([sys.executable, str(helper), *sys.argv[1:], '--module', module.name], check=True)


if __name__ == '__main__':
    main()
