#!/usr/bin/env python3
"""
Multispectral Organizer Module
===============================

Organizes multispectral image files from RED and BLUE sensor folders
into a clean, structured directory layout.

Features:
- Automatic separation of calibration and regular images
- .dat file management
- Configurable calibration image range
- Detailed logging and reporting
- Collision-safe file handling

Structure:
    base_directory/
    ├── photos/          # Regular images
    ├── calibration/     # Calibration images (IMG_0000_1 to IMG_0000_11)
    └── dat_files/       # Data files

Author: Christian Rueda-Ayala
Date: November 2025
Version: 1.0.0
"""

import os
import sys
import shutil
import re
from pathlib import Path
from typing import List, Tuple, Optional
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('multispectral_organizer.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class MultispectralOrganizer:
    """
    Organizer for multispectral image files.
    
    Manages the organization of images from RED and BLUE sensor folders,
    separating calibration images from regular data collection images.
    
    Attributes:
        base_dir (Path): Base directory containing RED and BLUE folders
        calibration_range (Tuple[int, int]): Range of calibration image numbers
        preserve_source (bool): Whether to copy (True) or move (False) files
    """
    
    IMAGE_EXTENSIONS = [
        '*.jpg', '*.jpeg', '*.png', '*.tiff', '*.tif', 
        '*.bmp', '*.raw', '*.dng'
    ]
    
    def __init__(
        self, 
        base_directory: str = ".", 
        calibration_range: Tuple[int, int] = (1, 11),
        preserve_source: bool = False
    ):
        """
        Initialize the organizer.
        
        Args:
            base_directory (str): Base directory with RED and BLUE folders
            calibration_range (Tuple[int, int]): Calibration image number range
            preserve_source (bool): If True, copy files instead of moving them
        """
        self.base_dir = Path(base_directory).resolve()
        self.calibration_range = calibration_range
        self.preserve_source = preserve_source
        
        # Source folders
        self.red_dir = self.base_dir / "RED"
        self.blue_dir = self.base_dir / "BLUE"
        
        # Destination folders
        self.photos_dir = self.base_dir / "photos"
        self.calibration_dir = self.base_dir / "calibration"
        self.dat_files_dir = self.base_dir / "dat_files"
        
        # Calibration pattern
        min_num, max_num = calibration_range
        self.calibration_pattern = re.compile(
            rf'IMG_0000_([{min_num}-{max_num}]|1[0-{max_num-10}])\..*'
        )
        
        logger.info(f"Initialized MultispectralOrganizer at: {self.base_dir}")
        logger.info(f"Calibration range: {min_num}-{max_num}")
        logger.info(f"Mode: {'COPY' if preserve_source else 'MOVE'}")
    
    def validate_structure(self) -> bool:
        """
        Validate that source folder structure exists.
        
        Returns:
            bool: True if structure is valid
        """
        if not self.red_dir.exists():
            logger.error(f"RED folder not found: {self.red_dir}")
            return False
        
        if not self.blue_dir.exists():
            logger.error(f"BLUE folder not found: {self.blue_dir}")
            return False
        
        logger.info("✓ Source folder structure validated")
        return True
    
    def create_destination_folders(self) -> None:
        """Create destination folders if they don't exist."""
        folders = [self.photos_dir, self.calibration_dir, self.dat_files_dir]
        
        for folder in folders:
            if folder.exists():
                logger.warning(f"Folder exists, will merge: {folder.name}")
            else:
                folder.mkdir(exist_ok=True, parents=True)
                logger.info(f"✓ Created folder: {folder.name}")
    
    def get_all_images(self, source_dir: Path) -> List[Path]:
        """
        Get all images from numbered subdirectories.
        
        Args:
            source_dir (Path): Source directory (RED or BLUE)
            
        Returns:
            List[Path]: List of image file paths
        """
        images = []
        
        # Find numbered subdirectories
        subdirs = sorted([
            d for d in source_dir.iterdir() 
            if d.is_dir() and d.name.isdigit()
        ])
        
        for subdir in subdirs:
            for ext_pattern in self.IMAGE_EXTENSIONS:
                # Case-insensitive search
                images.extend(subdir.glob(ext_pattern))
                images.extend(subdir.glob(ext_pattern.upper()))
        
        logger.info(f"Found {len(images)} images in {source_dir.name}")
        return images
    
    def is_calibration_image(self, image_path: Path) -> bool:
        """
        Check if image is a calibration image.
        
        Args:
            image_path (Path): Image file path
            
        Returns:
            bool: True if calibration image
        """
        return bool(self.calibration_pattern.match(image_path.name))
    
    def get_unique_filename(self, dest_dir: Path, filename: str) -> str:
        """
        Generate unique filename to avoid collisions.
        
        Args:
            dest_dir (Path): Destination directory
            filename (str): Original filename
            
        Returns:
            str: Unique filename
        """
        dest_path = dest_dir / filename
        
        if not dest_path.exists():
            return filename
        
        # Add counter if file exists
        stem = dest_path.stem
        suffix = dest_path.suffix
        counter = 1
        
        while True:
            new_name = f"{stem}_{counter}{suffix}"
            if not (dest_dir / new_name).exists():
                return new_name
            counter += 1
    
    def organize_images(self) -> Tuple[int, int]:
        """
        Organize images into photos and calibration folders.
        
        Returns:
            Tuple[int, int]: (regular images, calibration images) counts
        """
        regular_count = 0
        calibration_count = 0
        
        for source_folder in [self.red_dir, self.blue_dir]:
            if not source_folder.exists():
                continue
            
            images = self.get_all_images(source_folder)
            
            for image_path in images:
                try:
                    if self.is_calibration_image(image_path):
                        dest_dir = self.calibration_dir
                        calibration_count += 1
                    else:
                        dest_dir = self.photos_dir
                        regular_count += 1
                    
                    # Get unique filename
                    unique_name = self.get_unique_filename(
                        dest_dir, 
                        image_path.name
                    )
                    dest_path = dest_dir / unique_name
                    
                    # Copy or move
                    if self.preserve_source:
                        shutil.copy2(image_path, dest_path)
                    else:
                        shutil.move(str(image_path), str(dest_path))
                    
                    logger.debug(f"Processed: {image_path.name} → {dest_dir.name}/")
                    
                except Exception as e:
                    logger.error(f"Error processing {image_path}: {e}")
        
        return regular_count, calibration_count
    
    def organize_dat_files(self) -> int:
        """
        Organize .dat files into dat_files folder.
        
        Returns:
            int: Number of .dat files processed
        """
        dat_files = list(self.base_dir.rglob("*.dat"))
        dat_count = 0
        
        for dat_file in dat_files:
            # Skip if already in destination
            if dat_file.parent == self.dat_files_dir:
                continue
            
            try:
                unique_name = self.get_unique_filename(
                    self.dat_files_dir,
                    dat_file.name
                )
                dest_path = self.dat_files_dir / unique_name
                
                if self.preserve_source:
                    shutil.copy2(dat_file, dest_path)
                else:
                    shutil.move(str(dat_file), str(dest_path))
                
                dat_count += 1
                logger.debug(f"Processed: {dat_file.name} → dat_files/")
                
            except Exception as e:
                logger.error(f"Error moving {dat_file}: {e}")
        
        return dat_count
    
    def cleanup_empty_folders(self) -> None:
        """Remove empty source folders after organization."""
        if self.preserve_source:
            logger.info("Skipping cleanup (preserve_source=True)")
            return
        
        for folder in [self.red_dir, self.blue_dir]:
            if not folder.exists():
                continue
            
            try:
                # Check if folder is empty (including subdirectories)
                if not any(folder.rglob('*')):
                    shutil.rmtree(folder)
                    logger.info(f"✓ Removed empty folder: {folder.name}")
                else:
                    logger.info(f"Folder not empty, preserved: {folder.name}")
            except Exception as e:
                logger.warning(f"Could not remove {folder.name}: {e}")
    
    def generate_report(
        self, 
        regular_images: int, 
        calibration_images: int, 
        dat_files: int
    ) -> None:
        """
        Generate organization summary report.
        
        Args:
            regular_images (int): Regular images processed
            calibration_images (int): Calibration images processed
            dat_files (int): .dat files processed
        """
        print("\n" + "="*70)
        print("MULTISPECTRAL ORGANIZATION REPORT")
        print("="*70)
        print(f"📁 Regular images:      {regular_images:>6}")
        print(f"🔧 Calibration images:  {calibration_images:>6}")
        print(f"📄 Data files (.dat):   {dat_files:>6}")
        print(f"📍 Base directory:      {self.base_dir}")
        print("\nFinal structure:")
        print(f"├── photos/       ({regular_images} files)")
        print(f"├── calibration/  ({calibration_images} files)")
        print(f"└── dat_files/    ({dat_files} files)")
        print("="*70)
        
        # Validation warnings
        expected_calibration = self.calibration_range[1] - self.calibration_range[0] + 1
        if calibration_images < expected_calibration:
            print(f"⚠️  WARNING: Expected {expected_calibration} calibration images, "
                  f"found {calibration_images}")
        elif calibration_images == expected_calibration:
            print(f"✅ All {expected_calibration} calibration images found")
    
    def run(self) -> bool:
        """
        Execute the complete organization process.
        
        Returns:
            bool: True if successful
        """
        try:
            print("🚀 Starting multispectral file organization...")
            
            # Validate
            if not self.validate_structure():
                return False
            
            # Create destinations
            self.create_destination_folders()
            
            # Organize images
            print("📸 Organizing images...")
            regular_count, calibration_count = self.organize_images()
            
            # Organize .dat files
            print("📄 Organizing .dat files...")
            dat_count = self.organize_dat_files()
            
            # Cleanup
            print("🧹 Cleaning up...")
            self.cleanup_empty_folders()
            
            # Report
            self.generate_report(regular_count, calibration_count, dat_count)
            
            print("✅ Organization completed successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Error during organization: {e}")
            print(f"❌ Error: {e}")
            return False


def main():
    """Main entry point for command-line usage."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Multispectral Image File Organizer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /path/to/data
  %(prog)s /path/to/data --calibration-range 1 15
  %(prog)s . --preserve-source
        """
    )
    
    parser.add_argument(
        "directorio",
        nargs='?',
        default=".",
        help="Base directory containing RED and BLUE folders (default: current directory)"
    )
    
    parser.add_argument(
        "--calibration-range",
        nargs=2,
        type=int,
        metavar=('MIN', 'MAX'),
        default=[1, 11],
        help="Calibration image number range (default: 1 11)"
    )
    
    parser.add_argument(
        "--preserve-source",
        action="store_true",
        help="Copy files instead of moving them"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Configure logging
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    print("="*70)
    print("MULTISPECTRAL FILE ORGANIZER")
    print("="*70)
    
    try:
        # Create organizer
        organizer = MultispectralOrganizer(
            base_directory=args.directorio,
            calibration_range=tuple(args.calibration_range),
            preserve_source=args.preserve_source
        )
        
        # Run organization
        success = organizer.run()
        
        if success:
            print("\n🎉 Check 'multispectral_organizer.log' for details.")
            return 0
        else:
            print("\n❌ Organization failed. Check the log for errors.")
            return 1
            
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"❌ Fatal error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
