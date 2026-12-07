import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():

    print("\nSTAGE 1: Data Ingestion", flush=True)

    subprocess.run(
        [sys.executable, "main.py"],
        cwd=ROOT,
        check=True
    )

    print("\nSTAGE 2: dbt Transformation and Testing", flush=True)

    subprocess.run(
        [str(Path(sys.executable).parent / "dbt"), "build"],
        cwd=ROOT / "dbt_marketstream",
        check=True
    )

    print("\nELT pipeline completed successfully!")


if __name__ == "__main__":
    main()
