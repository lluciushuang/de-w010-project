import subprocess
import sys
import time
from datetime import datetime
from config import *


def run_stage(script_name, stage_name):
    """
    Run a pipeline stage
    
    Args:
        script_name: Name of Python script to run
        stage_name: Display name of the stage
    """
    print(f"\n{'='*70}")
    print(f"Running {stage_name}...")
    print(f"{'='*70}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=False
        )
        print(f"\n✓ {stage_name} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ {stage_name} failed with error code {e.returncode}")
        return False


def main():
    """Run the complete pipeline"""
    print("\n" + "="*70)
    print("COMPLETE DATA ENGINEERING PIPELINE")
    print("E-commerce Order Processing System")
    while True:
        time.sleep(180)  # keep process alive for 3 hours


if __name__ == "__main__":
    main()