"""
Metadata extraction utilities for image files.

This module provides functions to extract GPS and altitude metadata
from image files using ExifTool.
"""

import subprocess
import json
import logging
from typing import Optional, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)


def extract_altitude_exiftool(image_path: str) -> Optional[float]:
    """
    Extract altitude from image metadata using ExifTool.
    
    Attempts to extract GPSAltitude first, falls back to AbsoluteAltitude.
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        Optional[float]: Altitude in meters, or None if not available
        
    Examples:
        >>> altitude = extract_altitude_exiftool("IMG_0001.jpg")
        >>> print(f"Altitude: {altitude}m")
        Altitude: 245.3m
    """
    try:
        command = ['exiftool', '-j', '-GPSAltitude', '-AbsoluteAltitude', image_path]
        result = subprocess.run(
            command, 
            capture_output=True, 
            text=True, 
            check=True,
            timeout=10
        )
        
        metadata = json.loads(result.stdout)[0]
        altitude = metadata.get('GPSAltitude') or metadata.get('AbsoluteAltitude')
        
        if isinstance(altitude, str) and ' m' in altitude:
            altitude = float(altitude.replace(' m', ''))
        
        return float(altitude) if altitude is not None else None
        
    except subprocess.TimeoutExpired:
        logger.error(f"Timeout extracting metadata from {image_path}")
        return None
    except subprocess.CalledProcessError as e:
        logger.error(f"ExifTool error for {image_path}: {e}")
        return None
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        logger.error(f"Error parsing metadata from {image_path}: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error with {image_path}: {e}")
        return None


class MetadataExtractor:
    """
    Advanced metadata extractor with caching and batch processing capabilities.
    
    Attributes:
        cache (Dict): Cache for previously extracted metadata
        timeout (int): Timeout for ExifTool commands in seconds
    """
    
    def __init__(self, timeout: int = 10, enable_cache: bool = True):
        """
        Initialize the metadata extractor.
        
        Args:
            timeout (int): Timeout for ExifTool commands
            enable_cache (bool): Enable metadata caching
        """
        self.timeout = timeout
        self.enable_cache = enable_cache
        self.cache: Dict[str, Optional[float]] = {}
        
    def extract_altitude(self, image_path: str) -> Optional[float]:
        """
        Extract altitude with optional caching.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            Optional[float]: Altitude in meters
        """
        if self.enable_cache and image_path in self.cache:
            logger.debug(f"Using cached altitude for {image_path}")
            return self.cache[image_path]
        
        altitude = extract_altitude_exiftool(image_path)
        
        if self.enable_cache:
            self.cache[image_path] = altitude
            
        return altitude
    
    def extract_all_metadata(self, image_path: str) -> Dict[str, Any]:
        """
        Extract all available metadata from an image.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            Dict[str, Any]: Dictionary with all metadata fields
        """
        try:
            command = ['exiftool', '-j', image_path]
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
                timeout=self.timeout
            )
            
            metadata = json.loads(result.stdout)[0]
            return metadata
            
        except Exception as e:
            logger.error(f"Error extracting all metadata from {image_path}: {e}")
            return {}
    
    def clear_cache(self):
        """Clear the metadata cache."""
        self.cache.clear()
        logger.info("Metadata cache cleared")
    
    def get_cache_size(self) -> int:
        """
        Get the number of cached entries.
        
        Returns:
            int: Number of cached metadata entries
        """
        return len(self.cache)
