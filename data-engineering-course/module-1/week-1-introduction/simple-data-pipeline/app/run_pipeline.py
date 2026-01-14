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
        time.sleep(60)  # keep process alive

    

    # print("="*70)
    # print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # start_time = datetime.now()
    
    # # Pipeline stages
    # stages = [
    #     ('01_generate_data.py', 'Stage 1: Data Generation'),
    #     ('02_store_data.py', 'Stage 2: Data Storage'),
    #     ('03_transform_data.py', 'Stage 3: Data Transformation'),
    #     ('04_serve_data.py', 'Stage 4: Data Serving'),
    # ]
    
    # # Run each stage
    # results = []
    # for script, stage_name in stages:
    #     success = run_stage(script, stage_name)
    #     results.append((stage_name, success))
        
    #     if not success:
    #         print(f"\n✗ Pipeline stopped due to failure in {stage_name}")
    #         break
    
    # # Summary
    # end_time = datetime.now()
    # duration = (end_time - start_time).total_seconds()
    
    # print("\n" + "="*70)
    # print("PIPELINE EXECUTION SUMMARY")
    # print("="*70)
    
    # for stage_name, success in results:
    #     status = "✓ SUCCESS" if success else "✗ FAILED"
    #     print(f"{status:12} | {stage_name}")
    
    # if all(success for _, success in results):
    #     print("\n" + "="*70)
    #     print("✓ PIPELINE COMPLETED SUCCESSFULLY!")
    #     print("="*70)
    #     print(f"\nExecution time: {duration:.1f} seconds")
    #     print(f"Completed at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
    #     print(f"\nGenerated outputs:")
    #     print(f"  Raw data:       {RAW_DATA_DIR}")
    #     print(f"  Database:       {DATABASE_PATH}")
    #     print(f"  Processed data: {PROCESSED_DATA_DIR}")
    #     print(f"  Exports:        {EXPORTS_DIR}")
    # else:
    #     print("\n✗ Pipeline completed with errors")
    #     sys.exit(1)


if __name__ == "__main__":
    main()