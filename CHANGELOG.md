# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-06

### Added
- Initial release with complete project restructure
- Professional package structure with src/ layout
- `AltitudeChecker` class for GPS altitude validation
- `MultispectralOrganizer` class for file organization
- Comprehensive metadata extraction utilities
- Support for multiple image formats (JPG, TIFF, TIF, PNG, BMP, RAW)
- Command-line interfaces for both tools
- Python API for programmatic usage
- Configurable altitude change thresholds
- Multiple output formats (CSV, JSON, Excel)
- Detailed logging with separate log files
- Collision-safe file handling with unique naming
- Caching support for metadata extraction
- Unit tests for core functionality
- Complete documentation:
  - README.md with installation and usage
  - API reference documentation
  - Usage examples and workflows
  - Sample workflow scripts
- Setup.py for package installation
- Requirements.txt with all dependencies
- .gitignore for clean repository
- MIT License

### Features
- **Altitude Checker:**
  - Robust GPS altitude extraction using ExifTool
  - Detection of significant altitude changes
  - Support for GPSAltitude and AbsoluteAltitude fields
  - Configurable change threshold
  - Detailed reports with statistics
  - Multiple export formats

- **Multispectral Organizer:**
  - Automatic separation of calibration vs regular images
  - .dat file management
  - Configurable calibration image ranges
  - Copy or move modes for file handling
  - Empty folder cleanup
  - Collision detection and resolution
  - Comprehensive reporting

### Documentation
- Complete API reference with all classes and methods
- Extensive usage examples
- Python API usage guide
- Command-line interface documentation
- Workflow examples for common scenarios
- Error handling guide

### Testing
- Unit tests for AltitudeChecker
- Unit tests for MultispectralOrganizer
- Unit tests for metadata utilities
- Mock-based testing for ExifTool integration

### Development
- Professional project structure
- Type hints throughout codebase
- Comprehensive logging
- Error handling and validation
- PEP 8 compliant code style

## [Unreleased]

### Planned
- GUI application for non-technical users
- Progress bars for long operations
- Parallel processing for large datasets
- Integration with cloud storage
- Support for additional metadata fields
- Advanced filtering and search capabilities
- Batch processing improvements
- Performance optimizations

---

[1.0.0]: https://github.com/christianrueda/multi_alttitude_check/releases/tag/v1.0.0
