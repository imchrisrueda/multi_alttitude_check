"""
Sample workflow demonstrating complete dataset processing.

This example shows how to:
1. Organize multispectral files
2. Check altitude consistency
3. Generate reports
4. Analyze results

Author: Christian Rueda-Ayala
Date: November 2025
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.altitude_checker import AltitudeChecker
from src.multispectral_organizer import MultispectralOrganizer
import pandas as pd


def process_complete_dataset(base_path: str, threshold: float = 10.0):
    """
    Process a complete multispectral dataset.
    
    Args:
        base_path: Path to the base directory
        threshold: Altitude change threshold in meters
    """
    print("="*70)
    print("COMPLETE DATASET PROCESSING WORKFLOW")
    print("="*70)
    print(f"Base path: {base_path}")
    print(f"Altitude threshold: {threshold}m\n")
    
    # Step 1: Organize files
    print("STEP 1: Organizing files")
    print("-"*70)
    
    organizer = MultispectralOrganizer(
        base_directory=base_path,
        calibration_range=(1, 11),
        preserve_source=False
    )
    
    if not organizer.run():
        print("❌ Organization failed!")
        return False
    
    print("\n✅ Organization completed\n")
    
    # Step 2: Check altitude in photos
    print("STEP 2: Checking altitude in photos")
    print("-"*70)
    
    photos_dir = Path(base_path) / "photos"
    
    if not photos_dir.exists():
        print("❌ Photos directory not found!")
        return False
    
    checker = AltitudeChecker(threshold=threshold)
    results = checker.process_directory(str(photos_dir))
    
    if results.empty:
        print("⚠️  No images found in photos directory")
        return False
    
    print(f"\n✅ Processed {len(results)} images\n")
    
    # Step 3: Analyze results
    print("STEP 3: Analyzing results")
    print("-"*70)
    
    # Count issues
    issues = results[results['Estado'].str.contains('Cambio', na=False)]
    missing = results[results['Altitud (m)'] == "No disponible"]
    ok_images = results[results['Estado'] == 'OK']
    
    print(f"Total images: {len(results)}")
    print(f"  ✅ OK: {len(ok_images)}")
    print(f"  ⚠️  Altitude changes: {len(issues)}")
    print(f"  ❌ Missing altitude: {len(missing)}")
    
    # Calculate statistics if differences available
    if 'Diferencia (m)' in results.columns:
        valid_diffs = results['Diferencia (m)'].dropna()
        if len(valid_diffs) > 0:
            print(f"\nAltitude change statistics:")
            print(f"  Average: {valid_diffs.mean():.2f}m")
            print(f"  Maximum: {valid_diffs.max():.2f}m")
            print(f"  Minimum: {valid_diffs.min():.2f}m")
    
    # Show problematic images
    if len(issues) > 0:
        print(f"\n⚠️  Images with altitude changes >  {threshold}m:")
        print(issues[['Archivo', 'Altitud (m)', 'Diferencia (m)']].to_string(index=False))
    
    print()
    
    # Step 4: Save reports
    print("STEP 4: Saving reports")
    print("-"*70)
    
    report_path = Path(base_path) / "altitude_report.csv"
    checker.save_report(results, str(report_path), format='csv')
    print(f"✅ CSV report saved: {report_path}")
    
    # Save JSON for problematic images
    if len(issues) > 0:
        issues_path = Path(base_path) / "altitude_issues.json"
        issues.to_json(issues_path, orient='records', indent=2)
        print(f"✅ Issues report saved: {issues_path}")
    
    # Step 5: Check calibration images (optional)
    calibration_dir = Path(base_path) / "calibration"
    if calibration_dir.exists():
        print("\nSTEP 5: Checking calibration images")
        print("-"*70)
        
        cal_results = checker.process_directory(str(calibration_dir))
        if not cal_results.empty:
            cal_report_path = Path(base_path) / "calibration_report.csv"
            checker.save_report(cal_results, str(cal_report_path), format='csv')
            print(f"✅ Calibration report saved: {cal_report_path}")
    
    print("\n" + "="*70)
    print("✅ WORKFLOW COMPLETED SUCCESSFULLY")
    print("="*70)
    
    return True


def batch_process_multiple_datasets(parent_dir: str):
    """
    Process multiple datasets in subdirectories.
    
    Args:
        parent_dir: Parent directory containing multiple datasets
    """
    parent_path = Path(parent_dir)
    
    # Find all subdirectories with RED and BLUE folders
    datasets = []
    for item in parent_path.iterdir():
        if item.is_dir():
            if (item / "RED").exists() and (item / "BLUE").exists():
                datasets.append(item)
    
    if not datasets:
        print("No datasets found!")
        return
    
    print(f"Found {len(datasets)} datasets to process\n")
    
    results_summary = []
    
    for dataset in datasets:
        print(f"\n{'='*70}")
        print(f"Processing: {dataset.name}")
        print('='*70)
        
        success = process_complete_dataset(str(dataset))
        
        results_summary.append({
            'Dataset': dataset.name,
            'Status': '✅ Success' if success else '❌ Failed'
        })
    
    # Print summary
    print("\n" + "="*70)
    print("BATCH PROCESSING SUMMARY")
    print("="*70)
    
    summary_df = pd.DataFrame(results_summary)
    print(summary_df.to_string(index=False))


def main():
    """Main entry point for the example."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Sample workflow for multispectral dataset processing"
    )
    
    parser.add_argument(
        "path",
        help="Path to dataset or parent directory"
    )
    
    parser.add_argument(
        "--batch",
        action="store_true",
        help="Process multiple datasets in subdirectories"
    )
    
    parser.add_argument(
        "--threshold",
        type=float,
        default=10.0,
        help="Altitude change threshold (default: 10.0)"
    )
    
    args = parser.parse_args()
    
    try:
        if args.batch:
            batch_process_multiple_datasets(args.path)
        else:
            success = process_complete_dataset(args.path, args.threshold)
            sys.exit(0 if success else 1)
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Processing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
