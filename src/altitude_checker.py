#!/usr/bin/env python3
"""
Altitude Checker Module
=======================

Validates and analyzes GPS altitude data from multispectral images.
Detects significant altitude changes between consecutive images.

Features:
- Robust metadata extraction using ExifTool
- Configurable altitude change thresholds
- Multiple output formats (table, CSV, JSON)
- Detailed logging and error handling

Author: Christian Rueda-Ayala
Date: November 2025
Version: 1.0.0
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Optional, Tuple
import pandas as pd

from .utils.metadata import extract_altitude_exiftool

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AltitudeChecker:
    """
    GPS altitude checker for multispectral image sequences.
    
    Analyzes altitude metadata from images and detects significant
    changes that might indicate data quality issues.
    
    Attributes:
        threshold (float): Altitude change threshold in meters
        supported_formats (Tuple[str, ...]): Supported image formats
    """
    
    SUPPORTED_FORMATS = ('.jpg', '.jpeg', '.tif', '.tiff', '.png', '.bmp')
    
    def __init__(self, threshold: float = 10.0):
        """
        Initialize the altitude checker.
        
        Args:
            threshold (float): Threshold for altitude change detection in meters
        """
        self.threshold = threshold
        logger.info(f"AltitudeChecker initialized with threshold={threshold}m")
    
    def get_image_files(self, directory: str) -> List[Path]:
        """
        Get all supported image files from a directory.
        
        Args:
            directory (str): Path to the directory
            
        Returns:
            List[Path]: Sorted list of image file paths
        """
        dir_path = Path(directory)
        
        if not dir_path.exists():
            raise FileNotFoundError(f"Directory not found: {directory}")
        
        if not dir_path.is_dir():
            raise NotADirectoryError(f"Not a directory: {directory}")
        
        image_files = [
            f for f in dir_path.iterdir()
            if f.suffix.lower() in self.SUPPORTED_FORMATS
        ]
        
        return sorted(image_files)
    
    def check_altitude_change(
        self, 
        current_altitude: Optional[float], 
        previous_altitude: Optional[float]
    ) -> Tuple[str, Optional[float]]:
        """
        Check if altitude change exceeds threshold.
        
        Args:
            current_altitude: Current image altitude in meters
            previous_altitude: Previous image altitude in meters
            
        Returns:
            Tuple[str, Optional[float]]: (status message, altitude difference)
        """
        if current_altitude is None:
            return "Altitud no disponible", None
        
        if previous_altitude is None:
            return "Sin comparación", None
        
        altitude_diff = abs(current_altitude - previous_altitude)
        
        if altitude_diff > self.threshold:
            return f"Cambio >{self.threshold}m", altitude_diff
        else:
            return "OK", altitude_diff
    
    def process_directory(self, directory: str) -> pd.DataFrame:
        """
        Process all images in a directory and generate altitude report.
        
        Args:
            directory (str): Path to the directory containing images
            
        Returns:
            pd.DataFrame: DataFrame with altitude analysis results
        """
        try:
            image_files = self.get_image_files(directory)
            
            if not image_files:
                logger.warning(f"No image files found in {directory}")
                return pd.DataFrame()
            
            logger.info(f"Processing {len(image_files)} images from {directory}")
            
            data = []
            previous_altitude = None
            
            for image_file in image_files:
                current_altitude = extract_altitude_exiftool(str(image_file))
                
                status, altitude_diff = self.check_altitude_change(
                    current_altitude, 
                    previous_altitude
                )
                
                # Prepare row data
                row = {
                    "Archivo": image_file.name,
                    "Altitud (m)": (
                        round(current_altitude, 2) 
                        if current_altitude is not None 
                        else "No disponible"
                    ),
                    "Estado": status
                }
                
                # Add altitude difference if available
                if altitude_diff is not None:
                    row["Diferencia (m)"] = round(altitude_diff, 2)
                
                data.append(row)
                
                # Update previous altitude for next iteration
                if current_altitude is not None:
                    previous_altitude = current_altitude
            
            df = pd.DataFrame(data)
            
            # Log summary statistics
            self._log_summary(df)
            
            return df
            
        except Exception as e:
            logger.error(f"Error processing directory {directory}: {e}")
            raise
    
    def _log_summary(self, df: pd.DataFrame) -> None:
        """
        Log summary statistics from the analysis.
        
        Args:
            df (pd.DataFrame): Results dataframe
        """
        if df.empty:
            return
        
        total_images = len(df)
        issues = len(df[df['Estado'].str.contains('Cambio', na=False)])
        no_altitude = len(df[df['Altitud (m)'] == "No disponible"])
        
        logger.info(f"Summary: {total_images} images processed")
        logger.info(f"  - Issues detected: {issues}")
        logger.info(f"  - Missing altitude: {no_altitude}")
    
    def save_report(
        self, 
        df: pd.DataFrame, 
        output_path: str, 
        format: str = 'csv'
    ) -> None:
        """
        Save analysis report to file.
        
        Args:
            df (pd.DataFrame): Results dataframe
            output_path (str): Output file path
            format (str): Output format ('csv', 'json', 'excel')
        """
        output_path = Path(output_path)
        
        if format == 'csv':
            df.to_csv(output_path, index=False)
        elif format == 'json':
            df.to_json(output_path, orient='records', indent=2)
        elif format == 'excel':
            df.to_excel(output_path, index=False)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        logger.info(f"Report saved to {output_path}")


def main():
    """Main entry point for command-line usage."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="GPS Altitude Checker for Multispectral Images",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /path/to/images
  %(prog)s /path/to/images --threshold 15 --output report.csv
  %(prog)s /path/to/images --output report.json --format json
        """
    )
    
    parser.add_argument(
        "directorio",
        help="Path to directory containing images"
    )
    
    parser.add_argument(
        "-t", "--threshold",
        type=float,
        default=10.0,
        help="Altitude change threshold in meters (default: 10.0)"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Save report to file (optional)"
    )
    
    parser.add_argument(
        "-f", "--format",
        choices=['csv', 'json', 'excel'],
        default='csv',
        help="Output format (default: csv)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Configure logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        # Create checker and process directory
        checker = AltitudeChecker(threshold=args.threshold)
        results = checker.process_directory(args.directorio)
        
        if results.empty:
            print("No images found or processed.")
            return 1
        
        # Display results
        print("\n" + "="*70)
        print("ALTITUDE ANALYSIS REPORT")
        print("="*70)
        print(results.to_string(index=False))
        print("="*70 + "\n")
        
        # Save if requested
        if args.output:
            checker.save_report(results, args.output, args.format)
            print(f"✅ Report saved to: {args.output}")
        
        return 0
        
    except Exception as e:
        logger.error(f"Error: {e}")
        print(f"❌ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
