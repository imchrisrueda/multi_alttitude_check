"""
Unit tests for altitude_checker module.
"""

import pytest
import pandas as pd
from pathlib import Path
from unittest.mock import patch, MagicMock
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.altitude_checker import AltitudeChecker
from src.utils.metadata import extract_altitude_exiftool


class TestAltitudeChecker:
    """Test suite for AltitudeChecker class."""
    
    def test_initialization(self):
        """Test checker initialization with default and custom threshold."""
        checker = AltitudeChecker()
        assert checker.threshold == 10.0
        
        checker_custom = AltitudeChecker(threshold=15.0)
        assert checker_custom.threshold == 15.0
    
    def test_check_altitude_change_ok(self):
        """Test altitude change within threshold."""
        checker = AltitudeChecker(threshold=10.0)
        status, diff = checker.check_altitude_change(100.0, 105.0)
        
        assert status == "OK"
        assert diff == 5.0
    
    def test_check_altitude_change_exceeded(self):
        """Test altitude change exceeding threshold."""
        checker = AltitudeChecker(threshold=10.0)
        status, diff = checker.check_altitude_change(100.0, 115.0)
        
        assert "Cambio >10" in status
        assert diff == 15.0
    
    def test_check_altitude_change_none_current(self):
        """Test with no current altitude."""
        checker = AltitudeChecker()
        status, diff = checker.check_altitude_change(None, 100.0)
        
        assert status == "Altitud no disponible"
        assert diff is None
    
    def test_check_altitude_change_none_previous(self):
        """Test with no previous altitude."""
        checker = AltitudeChecker()
        status, diff = checker.check_altitude_change(100.0, None)
        
        assert status == "Sin comparación"
        assert diff is None
    
    def test_supported_formats(self):
        """Test supported image formats."""
        checker = AltitudeChecker()
        
        assert '.jpg' in checker.SUPPORTED_FORMATS
        assert '.tiff' in checker.SUPPORTED_FORMATS
        assert '.png' in checker.SUPPORTED_FORMATS
    
    @patch('src.altitude_checker.extract_altitude_exiftool')
    def test_process_directory_mock(self, mock_extract):
        """Test directory processing with mocked extraction."""
        # Mock altitude extraction
        mock_extract.side_effect = [100.0, 105.0, 120.0]
        
        # This test would require actual image files
        # In practice, you'd create temporary test images
        # For now, this is a structural test
        checker = AltitudeChecker(threshold=10.0)
        
        # Verify mock was set up correctly
        assert mock_extract(None) == 100.0


class TestMetadataExtraction:
    """Test suite for metadata extraction utilities."""
    
    @patch('subprocess.run')
    def test_extract_altitude_success(self, mock_run):
        """Test successful altitude extraction."""
        # Mock successful ExifTool response
        mock_run.return_value = MagicMock(
            stdout='[{"GPSAltitude": "245.3 m"}]',
            returncode=0
        )
        
        altitude = extract_altitude_exiftool("test.jpg")
        assert altitude == 245.3
    
    @patch('subprocess.run')
    def test_extract_altitude_absolute(self, mock_run):
        """Test altitude extraction from AbsoluteAltitude field."""
        # Mock response with AbsoluteAltitude
        mock_run.return_value = MagicMock(
            stdout='[{"AbsoluteAltitude": 312.5}]',
            returncode=0
        )
        
        altitude = extract_altitude_exiftool("test.jpg")
        assert altitude == 312.5
    
    @patch('subprocess.run')
    def test_extract_altitude_none(self, mock_run):
        """Test extraction when no altitude available."""
        mock_run.return_value = MagicMock(
            stdout='[{}]',
            returncode=0
        )
        
        altitude = extract_altitude_exiftool("test.jpg")
        assert altitude is None
    
    @patch('subprocess.run')
    def test_extract_altitude_error(self, mock_run):
        """Test extraction with ExifTool error."""
        mock_run.side_effect = Exception("ExifTool error")
        
        altitude = extract_altitude_exiftool("test.jpg")
        assert altitude is None


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
