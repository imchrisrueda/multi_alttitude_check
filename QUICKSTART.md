# Quick Start Guide

Welcome to Multi Altitude Check! This guide will get you up and running in 5 minutes.

## ⚡ Quick Installation

```bash
# 1. Install ExifTool (if not already installed)
sudo apt-get install libimage-exiftool-perl  # Ubuntu/Debian
# brew install exiftool  # macOS

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. (Optional) Install package
pip install -e .
```

## 🎯 Quick Usage

### Organize Multispectral Files

```bash
# Run in directory with RED and BLUE folders
python -m src.multispectral_organizer .
```

**Result:** Creates organized folders:
- `photos/` - Regular images
- `calibration/` - Calibration images
- `dat_files/` - Data files

### Check GPS Altitude

```bash
# Check altitude in your photos
python -m src.altitude_checker photos/
```

**Result:** Shows altitude analysis and detects issues.

### Save Reports

```bash
# Save as CSV
python -m src.altitude_checker photos/ --output report.csv

# Save as JSON
python -m src.altitude_checker photos/ --output report.json --format json
```

## 📝 Common Workflows

### Complete Dataset Processing

```bash
# 1. Organize files
python -m src.multispectral_organizer /path/to/data

# 2. Check altitudes
python -m src.altitude_checker /path/to/data/photos --output altitude_report.csv
```

### Use the Sample Workflow

```bash
# Process complete dataset with one command
python examples/sample_workflow.py /path/to/data
```

## 🔧 Configuration Options

### Custom Altitude Threshold

```bash
python -m src.altitude_checker photos/ --threshold 15
```

### Custom Calibration Range

```bash
python -m src.multispectral_organizer . --calibration-range 1 15
```

### Preserve Source Files (Copy instead of Move)

```bash
python -m src.multispectral_organizer . --preserve-source
```

## 🐍 Python API

```python
from src.altitude_checker import AltitudeChecker
from src.multispectral_organizer import MultispectralOrganizer

# Organize files
organizer = MultispectralOrganizer("/path/to/data")
organizer.run()

# Check altitudes
checker = AltitudeChecker(threshold=10.0)
results = checker.process_directory("/path/to/data/photos")
checker.save_report(results, "report.csv")
```

## ❓ Need Help?

- 📖 See [README.md](README.md) for complete documentation
- 💡 Check [docs/usage_examples.md](docs/usage_examples.md) for more examples
- 🔍 Read [docs/api_reference.md](docs/api_reference.md) for API details
- 🐛 Report issues on GitHub

## ⚠️ Troubleshooting

**ExifTool not found?**
```bash
# Install it first
sudo apt-get install libimage-exiftool-perl
```

**No images found?**
- Check directory path
- Verify image extensions (.jpg, .tif, etc.)
- Use `--verbose` flag for details

**Permission errors?**
```bash
chmod -R u+rw /path/to/data
```

---

Ready to get started? Run your first command! 🚀
