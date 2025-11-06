# Legacy Files

This directory contains the original script files before project restructuring.

## Original Files

- `multi_check.py` - Original altitude checker script
- `multi_pic_organizer.py` - Original file organizer script
- `file_organizer.log` - Old log file

## Migration to New Structure

These files have been refactored into the new professional structure:

### Old → New

- `multi_check.py` → `src/altitude_checker.py`
- `multi_pic_organizer.py` → `src/multispectral_organizer.py`

## Why Keep Legacy Files?

- Reference for original implementation
- Backward compatibility testing
- Historical record

## Using New Structure

Please use the new modules instead:

```python
# Old way
python multi_check.py /path/to/images

# New way
python -m src.altitude_checker /path/to/images
```

```python
# Old way
python multi_pic_organizer.py /path/to/data

# New way
python -m src.multispectral_organizer /path/to/data
```

## Benefits of New Structure

✅ Better organization
✅ Proper package structure
✅ Unit tests
✅ Complete documentation
✅ Python API
✅ Extensibility
✅ Professional standards

---

For current documentation, see the main [README.md](../README.md).
