# Usage Examples

This document provides detailed examples of how to use the Multi Altitude Check tools.

## Table of Contents

1. [Altitude Checker Examples](#altitude-checker-examples)
2. [Multispectral Organizer Examples](#multispectral-organizer-examples)
3. [Combined Workflows](#combined-workflows)
4. [Python API Usage](#python-api-usage)

---

## Altitude Checker Examples

### Basic Usage

Check altitude in a directory:

```bash
python -m src.altitude_checker /path/to/images
```

### Custom Threshold

Use a different altitude change threshold (15 meters):

```bash
python -m src.altitude_checker /path/to/images --threshold 15
```

### Save Report to CSV

```bash
python -m src.altitude_checker /path/to/images --output altitude_report.csv
```

### JSON Output

```bash
python -m src.altitude_checker /path/to/images --output report.json --format json
```

### Verbose Mode

Enable detailed logging:

```bash
python -m src.altitude_checker /path/to/images --verbose
```

---

## Multispectral Organizer Examples

### Basic Organization

Organize files in current directory:

```bash
python -m src.multispectral_organizer .
```

### Specify Base Directory

```bash
python -m src.multispectral_organizer /path/to/data
```

### Custom Calibration Range

If your calibration images range from 1 to 15:

```bash
python -m src.multispectral_organizer /path/to/data --calibration-range 1 15
```

### Preserve Source Files

Copy instead of moving files:

```bash
python -m src.multispectral_organizer /path/to/data --preserve-source
```

### Verbose Mode

```bash
python -m src.multispectral_organizer /path/to/data --verbose
```

---

## Combined Workflows

### Complete Processing Pipeline

```bash
# 1. Organize files
python -m src.multispectral_organizer /path/to/raw_data

# 2. Check altitude in organized photos
python -m src.altitude_checker /path/to/raw_data/photos --output altitude_report.csv

# 3. Check altitude in calibration images
python -m src.altitude_checker /path/to/raw_data/calibration --output calibration_report.csv
```

### Batch Processing Multiple Directories

```bash
#!/bin/bash
# process_all.sh

for dir in data_*/; do
    echo "Processing $dir"
    python -m src.multispectral_organizer "$dir"
    python -m src.altitude_checker "$dir/photos" --output "${dir}/altitude_report.csv"
done
```

---

## Python API Usage

### Using Altitude Checker in Python

```python
from src.altitude_checker import AltitudeChecker

# Create checker with custom threshold
checker = AltitudeChecker(threshold=15.0)

# Process directory
results = checker.process_directory("/path/to/images")

# Print results
print(results)

# Save to CSV
checker.save_report(results, "output.csv", format='csv')

# Save to JSON
checker.save_report(results, "output.json", format='json')
```

### Using Multispectral Organizer in Python

```python
from src.multispectral_organizer import MultispectralOrganizer

# Create organizer
organizer = MultispectralOrganizer(
    base_directory="/path/to/data",
    calibration_range=(1, 11),
    preserve_source=False
)

# Validate structure
if organizer.validate_structure():
    # Run organization
    success = organizer.run()
    
    if success:
        print("Organization completed successfully!")
```

### Advanced: Custom Processing

```python
from src.altitude_checker import AltitudeChecker
from src.multispectral_organizer import MultispectralOrganizer
import pandas as pd

def process_dataset(base_path):
    """Process a complete multispectral dataset."""
    
    # Step 1: Organize files
    print("Step 1: Organizing files...")
    organizer = MultispectralOrganizer(base_directory=base_path)
    if not organizer.run():
        print("Organization failed!")
        return
    
    # Step 2: Check altitude in photos
    print("Step 2: Checking altitude...")
    checker = AltitudeChecker(threshold=10.0)
    results = checker.process_directory(f"{base_path}/photos")
    
    # Step 3: Analyze results
    print("Step 3: Analyzing results...")
    issues = results[results['Estado'].str.contains('Cambio', na=False)]
    
    if len(issues) > 0:
        print(f"Warning: {len(issues)} altitude issues detected!")
        print(issues)
    else:
        print("No altitude issues detected.")
    
    # Step 4: Save report
    checker.save_report(results, f"{base_path}/altitude_report.csv")
    
    return results

# Use it
results = process_dataset("/path/to/dataset")
```

### Metadata Extraction Only

```python
from src.utils.metadata import extract_altitude_exiftool, MetadataExtractor

# Simple extraction
altitude = extract_altitude_exiftool("image.jpg")
print(f"Altitude: {altitude}m")

# Using advanced extractor with caching
extractor = MetadataExtractor(enable_cache=True)

for image in ["img1.jpg", "img2.jpg", "img3.jpg"]:
    altitude = extractor.extract_altitude(image)
    print(f"{image}: {altitude}m")

# Get all metadata
all_metadata = extractor.extract_all_metadata("image.jpg")
print(all_metadata)
```

### Filtering and Analysis

```python
from src.altitude_checker import AltitudeChecker
import pandas as pd

# Process directory
checker = AltitudeChecker()
df = checker.process_directory("/path/to/images")

# Filter images with issues
issues = df[df['Estado'] != 'OK']
print(f"Images with issues:\n{issues}")

# Calculate statistics
if 'Diferencia (m)' in df.columns:
    avg_diff = df['Diferencia (m)'].mean()
    max_diff = df['Diferencia (m)'].max()
    print(f"Average altitude change: {avg_diff:.2f}m")
    print(f"Maximum altitude change: {max_diff:.2f}m")

# Export filtered results
issues.to_csv("problem_images.csv", index=False)
```

---

## Tips and Best Practices

### 1. Always Backup Data

Before running the organizer, make a backup:

```bash
cp -r original_data backup_data
python -m src.multispectral_organizer original_data
```

### 2. Use Preserve Mode for Testing

Test organization without moving files:

```bash
python -m src.multispectral_organizer /path/to/data --preserve-source
```

### 3. Check Logs

Both tools generate log files for troubleshooting:
- `multispectral_organizer.log`
- Console output for altitude_checker

### 4. Validate Results

After organization, verify the file counts:

```bash
ls -R photos/ | wc -l
ls -R calibration/ | wc -l
```

### 5. Handle Large Datasets

For very large datasets, consider processing in batches:

```python
from pathlib import Path
from src.altitude_checker import AltitudeChecker

checker = AltitudeChecker()
all_results = []

# Process in batches
subdirs = list(Path("/data").glob("batch_*"))
for subdir in subdirs:
    print(f"Processing {subdir}...")
    results = checker.process_directory(str(subdir))
    all_results.append(results)

# Combine results
import pandas as pd
combined = pd.concat(all_results, ignore_index=True)
checker.save_report(combined, "complete_report.csv")
```

---

## Error Handling

### Common Issues and Solutions

**Issue**: ExifTool not found
```bash
# Install ExifTool
sudo apt-get install libimage-exiftool-perl  # Ubuntu/Debian
brew install exiftool  # macOS
```

**Issue**: Permission denied
```bash
# Fix permissions
chmod -R u+rw /path/to/data
```

**Issue**: No images found
- Verify directory path is correct
- Check that images have supported extensions
- Use `--verbose` flag for detailed information

---

For more information, see the [README.md](../README.md) and [API Reference](api_reference.md).
