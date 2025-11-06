# API Reference

Complete API documentation for the Multi Altitude Check package.

## Table of Contents

- [altitude_checker](#altitude_checker)
- [multispectral_organizer](#multispectral_organizer)
- [utils.metadata](#utilsmetadata)

---

## altitude_checker

### Class: `AltitudeChecker`

GPS altitude checker for multispectral image sequences.

#### Constructor

```python
AltitudeChecker(threshold: float = 10.0)
```

**Parameters:**
- `threshold` (float): Altitude change threshold in meters. Default: 10.0

**Example:**
```python
checker = AltitudeChecker(threshold=15.0)
```

#### Methods

##### `get_image_files(directory: str) -> List[Path]`

Get all supported image files from a directory.

**Parameters:**
- `directory` (str): Path to the directory

**Returns:**
- `List[Path]`: Sorted list of image file paths

**Raises:**
- `FileNotFoundError`: If directory doesn't exist
- `NotADirectoryError`: If path is not a directory

##### `check_altitude_change(current_altitude, previous_altitude) -> Tuple[str, Optional[float]]`

Check if altitude change exceeds threshold.

**Parameters:**
- `current_altitude` (Optional[float]): Current image altitude in meters
- `previous_altitude` (Optional[float]): Previous image altitude in meters

**Returns:**
- `Tuple[str, Optional[float]]`: Status message and altitude difference

##### `process_directory(directory: str) -> pd.DataFrame`

Process all images in a directory and generate altitude report.

**Parameters:**
- `directory` (str): Path to directory containing images

**Returns:**
- `pd.DataFrame`: DataFrame with altitude analysis results

**Columns:**
- `Archivo`: Filename
- `Altitud (m)`: Altitude in meters
- `Estado`: Status (OK, Cambio >Xm, etc.)
- `Diferencia (m)`: Altitude difference (when available)

##### `save_report(df: pd.DataFrame, output_path: str, format: str = 'csv') -> None`

Save analysis report to file.

**Parameters:**
- `df` (pd.DataFrame): Results dataframe
- `output_path` (str): Output file path
- `format` (str): Output format ('csv', 'json', 'excel')

**Raises:**
- `ValueError`: If format is unsupported

#### Class Attributes

- `SUPPORTED_FORMATS` (Tuple[str, ...]): Supported image file extensions

---

## multispectral_organizer

### Class: `MultispectralOrganizer`

Organizer for multispectral image files.

#### Constructor

```python
MultispectralOrganizer(
    base_directory: str = ".",
    calibration_range: Tuple[int, int] = (1, 11),
    preserve_source: bool = False
)
```

**Parameters:**
- `base_directory` (str): Base directory with RED and BLUE folders
- `calibration_range` (Tuple[int, int]): Calibration image number range
- `preserve_source` (bool): If True, copy files instead of moving

**Example:**
```python
organizer = MultispectralOrganizer(
    base_directory="/data",
    calibration_range=(1, 15),
    preserve_source=True
)
```

#### Methods

##### `validate_structure() -> bool`

Validate that source folder structure exists.

**Returns:**
- `bool`: True if RED and BLUE folders exist

##### `create_destination_folders() -> None`

Create destination folders (photos, calibration, dat_files).

##### `get_all_images(source_dir: Path) -> List[Path]`

Get all images from numbered subdirectories.

**Parameters:**
- `source_dir` (Path): Source directory (RED or BLUE)

**Returns:**
- `List[Path]`: List of image file paths

##### `is_calibration_image(image_path: Path) -> bool`

Check if image is a calibration image.

**Parameters:**
- `image_path` (Path): Image file path

**Returns:**
- `bool`: True if calibration image

##### `get_unique_filename(dest_dir: Path, filename: str) -> str`

Generate unique filename to avoid collisions.

**Parameters:**
- `dest_dir` (Path): Destination directory
- `filename` (str): Original filename

**Returns:**
- `str`: Unique filename

##### `organize_images() -> Tuple[int, int]`

Organize images into photos and calibration folders.

**Returns:**
- `Tuple[int, int]`: (regular images count, calibration images count)

##### `organize_dat_files() -> int`

Organize .dat files into dat_files folder.

**Returns:**
- `int`: Number of .dat files processed

##### `cleanup_empty_folders() -> None`

Remove empty source folders after organization (if not preserving).

##### `generate_report(regular_images: int, calibration_images: int, dat_files: int) -> None`

Generate organization summary report.

##### `run() -> bool`

Execute the complete organization process.

**Returns:**
- `bool`: True if successful

#### Class Attributes

- `IMAGE_EXTENSIONS` (List[str]): Supported image file patterns

---

## utils.metadata

### Function: `extract_altitude_exiftool`

```python
extract_altitude_exiftool(image_path: str) -> Optional[float]
```

Extract altitude from image metadata using ExifTool.

**Parameters:**
- `image_path` (str): Path to the image file

**Returns:**
- `Optional[float]`: Altitude in meters, or None if not available

**Example:**
```python
altitude = extract_altitude_exiftool("IMG_0001.jpg")
print(f"Altitude: {altitude}m")
```

### Class: `MetadataExtractor`

Advanced metadata extractor with caching and batch processing.

#### Constructor

```python
MetadataExtractor(timeout: int = 10, enable_cache: bool = True)
```

**Parameters:**
- `timeout` (int): Timeout for ExifTool commands in seconds
- `enable_cache` (bool): Enable metadata caching

#### Methods

##### `extract_altitude(image_path: str) -> Optional[float]`

Extract altitude with optional caching.

**Parameters:**
- `image_path` (str): Path to the image file

**Returns:**
- `Optional[float]`: Altitude in meters

##### `extract_all_metadata(image_path: str) -> Dict[str, Any]`

Extract all available metadata from an image.

**Parameters:**
- `image_path` (str): Path to the image file

**Returns:**
- `Dict[str, Any]`: Dictionary with all metadata fields

##### `clear_cache() -> None`

Clear the metadata cache.

##### `get_cache_size() -> int`

Get the number of cached entries.

**Returns:**
- `int`: Number of cached metadata entries

#### Attributes

- `cache` (Dict): Cache for previously extracted metadata
- `timeout` (int): Timeout for ExifTool commands
- `enable_cache` (bool): Whether caching is enabled

---

## Command-Line Interface

### altitude_checker

```bash
python -m src.altitude_checker [-h] [-t THRESHOLD] [-o OUTPUT] 
                                [-f {csv,json,excel}] [-v] 
                                directorio
```

**Positional Arguments:**
- `directorio`: Path to directory containing images

**Optional Arguments:**
- `-t, --threshold THRESHOLD`: Altitude change threshold in meters (default: 10.0)
- `-o, --output OUTPUT`: Save report to file
- `-f, --format {csv,json,excel}`: Output format (default: csv)
- `-v, --verbose`: Enable verbose logging
- `-h, --help`: Show help message

### multispectral_organizer

```bash
python -m src.multispectral_organizer [-h] [--calibration-range MIN MAX]
                                       [--preserve-source] [-v]
                                       [directorio]
```

**Positional Arguments:**
- `directorio`: Base directory (default: current directory)

**Optional Arguments:**
- `--calibration-range MIN MAX`: Calibration image range (default: 1 11)
- `--preserve-source`: Copy files instead of moving
- `-v, --verbose`: Enable verbose logging
- `-h, --help`: Show help message

---

## Data Structures

### Altitude Report DataFrame

The `process_directory()` method returns a pandas DataFrame with these columns:

| Column | Type | Description |
|--------|------|-------------|
| Archivo | str | Image filename |
| Altitud (m) | float or str | Altitude in meters or "No disponible" |
| Estado | str | Status: "OK", "Cambio >Xm", "Sin comparación", or "Altitud no disponible" |
| Diferencia (m) | float | Altitude difference from previous image (when available) |

### Organization Report

The `generate_report()` method prints a summary with:

- Number of regular images processed
- Number of calibration images processed
- Number of .dat files processed
- Final directory structure
- Validation warnings

---

## Error Handling

All modules use Python's standard logging module:

```python
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

# Module loggers
logger = logging.getLogger(__name__)
```

Common exceptions:
- `FileNotFoundError`: File or directory not found
- `NotADirectoryError`: Path is not a directory
- `ValueError`: Invalid parameter value
- `subprocess.CalledProcessError`: ExifTool execution error

---

## Type Hints

The package uses Python type hints for better IDE support:

```python
from typing import List, Optional, Tuple, Dict, Any
from pathlib import Path
import pandas as pd
```

---

For usage examples, see [usage_examples.md](usage_examples.md).
