"""
Unit tests for multispectral_organizer module.
"""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.multispectral_organizer import MultispectralOrganizer


class TestMultispectralOrganizer:
    """Test suite for MultispectralOrganizer class."""
    
    def test_initialization_default(self):
        """Test organizer initialization with defaults."""
        organizer = MultispectralOrganizer()
        
        assert organizer.calibration_range == (1, 11)
        assert organizer.preserve_source is False
        assert organizer.base_dir.name in ['.', 'multi_alttitude_check']
    
    def test_initialization_custom(self):
        """Test organizer initialization with custom parameters."""
        organizer = MultispectralOrganizer(
            base_directory="/tmp/test",
            calibration_range=(1, 15),
            preserve_source=True
        )
        
        assert organizer.calibration_range == (1, 15)
        assert organizer.preserve_source is True
        assert str(organizer.base_dir) == "/tmp/test"
    
    def test_is_calibration_image(self):
        """Test calibration image detection."""
        organizer = MultispectralOrganizer()
        
        # Calibration images
        assert organizer.is_calibration_image(Path("IMG_0000_1.jpg")) is True
        assert organizer.is_calibration_image(Path("IMG_0000_5.tif")) is True
        assert organizer.is_calibration_image(Path("IMG_0000_11.jpg")) is True
        
        # Regular images
        assert organizer.is_calibration_image(Path("IMG_0001_1.jpg")) is False
        assert organizer.is_calibration_image(Path("IMG_0000_12.jpg")) is False
        assert organizer.is_calibration_image(Path("IMG_0023_4.jpg")) is False
    
    def test_get_unique_filename_no_collision(self, tmp_path):
        """Test unique filename generation without collision."""
        organizer = MultispectralOrganizer()
        
        unique_name = organizer.get_unique_filename(tmp_path, "test.jpg")
        assert unique_name == "test.jpg"
    
    def test_get_unique_filename_with_collision(self, tmp_path):
        """Test unique filename generation with collision."""
        organizer = MultispectralOrganizer()
        
        # Create existing file
        (tmp_path / "test.jpg").touch()
        
        unique_name = organizer.get_unique_filename(tmp_path, "test.jpg")
        assert unique_name == "test_1.jpg"
        
        # Create second collision
        (tmp_path / "test_1.jpg").touch()
        unique_name = organizer.get_unique_filename(tmp_path, "test.jpg")
        assert unique_name == "test_2.jpg"
    
    def test_image_extensions(self):
        """Test supported image extensions."""
        organizer = MultispectralOrganizer()
        
        assert '*.jpg' in organizer.IMAGE_EXTENSIONS
        assert '*.tiff' in organizer.IMAGE_EXTENSIONS
        assert '*.raw' in organizer.IMAGE_EXTENSIONS
    
    def test_validate_structure_missing_folders(self, tmp_path):
        """Test structure validation with missing folders."""
        organizer = MultispectralOrganizer(base_directory=str(tmp_path))
        
        # Should fail without RED and BLUE folders
        assert organizer.validate_structure() is False
    
    def test_validate_structure_success(self, tmp_path):
        """Test structure validation with correct folders."""
        # Create RED and BLUE folders
        (tmp_path / "RED").mkdir()
        (tmp_path / "BLUE").mkdir()
        
        organizer = MultispectralOrganizer(base_directory=str(tmp_path))
        assert organizer.validate_structure() is True
    
    def test_create_destination_folders(self, tmp_path):
        """Test destination folder creation."""
        organizer = MultispectralOrganizer(base_directory=str(tmp_path))
        organizer.create_destination_folders()
        
        assert (tmp_path / "photos").exists()
        assert (tmp_path / "calibration").exists()
        assert (tmp_path / "dat_files").exists()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
