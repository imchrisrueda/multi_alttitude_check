# Project Structure

```
multi_alttitude_check/
│
├── 📄 README.md                    # Main project documentation
├── 📄 QUICKSTART.md                # Quick start guide
├── 📄 CHANGELOG.md                 # Version history and changes
├── 📄 CONTRIBUTING.md              # Contribution guidelines
├── 📄 LICENSE                      # MIT License
├── 📄 requirements.txt             # Python dependencies
├── 📄 setup.py                     # Package installation script
├── 📄 setup.cfg                    # Configuration (flake8, pytest, mypy)
├── 📄 MANIFEST.in                  # Package manifest
├── 📄 .gitignore                   # Git ignore rules
├── 📄 verify_structure.sh          # Structure verification script
│
├── 📁 src/                         # Source code
│   ├── 📄 __init__.py              # Package initialization
│   ├── 📄 altitude_checker.py      # Altitude validation module
│   ├── 📄 multispectral_organizer.py # File organization module
│   └── 📁 utils/                   # Utilities
│       ├── 📄 __init__.py
│       └── 📄 metadata.py          # Metadata extraction utilities
│
├── 📁 tests/                       # Unit tests
│   ├── 📄 __init__.py
│   ├── 📄 test_altitude_checker.py # Altitude checker tests
│   └── 📄 test_organizer.py        # Organizer tests
│
├── 📁 docs/                        # Documentation
│   ├── 📄 usage_examples.md        # Usage examples and tutorials
│   └── 📄 api_reference.md         # Complete API reference
│
├── 📁 examples/                    # Example scripts
│   └── 📄 sample_workflow.py       # Complete workflow example
│
└── 📁 legacy/                      # Original scripts (archived)
    ├── 📄 README.md                # Legacy documentation
    ├── 📄 multi_check.py           # Original altitude checker
    └── 📄 multi_pic_organizer.py   # Original organizer
```

## Directory Descriptions

### Root Level Files

- **README.md**: Comprehensive project documentation with installation, usage, and examples
- **QUICKSTART.md**: Get started in 5 minutes with essential commands
- **CHANGELOG.md**: Detailed version history following semantic versioning
- **CONTRIBUTING.md**: Guidelines for contributing to the project
- **LICENSE**: MIT License for open source distribution
- **requirements.txt**: Python package dependencies
- **setup.py**: Package installation and distribution configuration
- **setup.cfg**: Tool configurations (flake8, pytest, mypy, coverage)
- **MANIFEST.in**: Files to include in package distribution
- **.gitignore**: Git ignore patterns for clean repository
- **verify_structure.sh**: Bash script to verify project structure

### src/ - Source Code

Main package directory with all production code:

- **altitude_checker.py**: 
  - `AltitudeChecker` class for GPS altitude validation
  - Command-line interface
  - Multiple output formats (CSV, JSON, Excel)
  - Configurable thresholds

- **multispectral_organizer.py**:
  - `MultispectralOrganizer` class for file organization
  - Separates calibration from regular images
  - Handles .dat files
  - Copy or move modes

- **utils/metadata.py**:
  - `extract_altitude_exiftool()` function
  - `MetadataExtractor` class with caching
  - Robust error handling
  - ExifTool integration

### tests/ - Unit Tests

Test suite using pytest:

- **test_altitude_checker.py**: Tests for altitude checking functionality
- **test_organizer.py**: Tests for file organization
- Mocked ExifTool integration
- Edge case coverage

### docs/ - Documentation

Comprehensive documentation:

- **usage_examples.md**: 
  - Basic and advanced usage examples
  - Command-line examples
  - Python API examples
  - Complete workflows
  - Batch processing examples
  - Tips and best practices

- **api_reference.md**:
  - Complete API documentation
  - All classes, methods, and functions
  - Parameter descriptions
  - Return types
  - Examples
  - CLI reference

### examples/ - Example Scripts

- **sample_workflow.py**:
  - Complete dataset processing workflow
  - Batch processing multiple datasets
  - Error handling
  - Reporting

### legacy/ - Original Scripts

Archived original scripts for reference:

- Original implementations before refactoring
- Maintained for backward compatibility reference
- Migration guide included

## File Counts

- Python modules: 9
- Test files: 2
- Documentation files: 7
- Configuration files: 4
- Example scripts: 1
- Total files: ~23

## Key Features by Location

### Professional Structure
- ✅ Proper package layout (src/)
- ✅ Separated tests
- ✅ Comprehensive documentation
- ✅ Example scripts
- ✅ Configuration files

### Code Organization
- ✅ Single Responsibility Principle
- ✅ DRY (Don't Repeat Yourself)
- ✅ Modular design
- ✅ Reusable utilities

### Documentation
- ✅ README with badges
- ✅ Quick start guide
- ✅ API reference
- ✅ Usage examples
- ✅ Contributing guidelines
- ✅ Changelog

### Quality Assurance
- ✅ Unit tests
- ✅ Linting configuration
- ✅ Type hints
- ✅ Error handling
- ✅ Logging

### Development Tools
- ✅ setup.py for installation
- ✅ requirements.txt
- ✅ .gitignore
- ✅ Verification script

## Usage Patterns

### As Package
```python
from src.altitude_checker import AltitudeChecker
from src.multispectral_organizer import MultispectralOrganizer
```

### As CLI
```bash
python -m src.altitude_checker
python -m src.multispectral_organizer
```

### As Installed Package
```bash
pip install -e .
altitude-check /path/to/images
multispectral-organize /path/to/data
```

---

This structure follows Python best practices and provides:
- 🎯 Clear organization
- 📚 Complete documentation
- 🧪 Testable code
- 🔧 Easy maintenance
- 📦 Distributable package
- 🚀 Production ready
