#!/bin/bash
#
# Project structure verification script
# Checks that all required files and directories exist
#

echo "=================================================="
echo "Multi Altitude Check - Structure Verification"
echo "=================================================="
echo ""

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
        return 0
    else
        echo -e "${RED}✗${NC} $1 (missing)"
        return 1
    fi
}

check_dir() {
    if [ -d "$1" ]; then
        echo -e "${GREEN}✓${NC} $1/"
        return 0
    else
        echo -e "${RED}✗${NC} $1/ (missing)"
        return 1
    fi
}

echo "Checking root files:"
echo "--------------------------------------------------"
check_file "README.md"
check_file "QUICKSTART.md"
check_file "CHANGELOG.md"
check_file "CONTRIBUTING.md"
check_file "LICENSE"
check_file "requirements.txt"
check_file "setup.py"
check_file "setup.cfg"
check_file "MANIFEST.in"
check_file ".gitignore"
echo ""

echo "Checking source code:"
echo "--------------------------------------------------"
check_dir "src"
check_file "src/__init__.py"
check_file "src/altitude_checker.py"
check_file "src/multispectral_organizer.py"
check_dir "src/utils"
check_file "src/utils/__init__.py"
check_file "src/utils/metadata.py"
echo ""

echo "Checking tests:"
echo "--------------------------------------------------"
check_dir "tests"
check_file "tests/__init__.py"
check_file "tests/test_altitude_checker.py"
check_file "tests/test_organizer.py"
echo ""

echo "Checking documentation:"
echo "--------------------------------------------------"
check_dir "docs"
check_file "docs/usage_examples.md"
check_file "docs/api_reference.md"
echo ""

echo "Checking examples:"
echo "--------------------------------------------------"
check_dir "examples"
check_file "examples/sample_workflow.py"
echo ""

echo "Checking legacy files:"
echo "--------------------------------------------------"
check_dir "legacy"
check_file "legacy/README.md"
echo ""

echo "=================================================="
echo "Verification complete!"
echo "=================================================="
echo ""

# Check Python syntax
echo "Checking Python syntax:"
echo "--------------------------------------------------"
for file in src/*.py src/utils/*.py tests/*.py examples/*.py; do
    if [ -f "$file" ]; then
        if python3 -m py_compile "$file" 2>/dev/null; then
            echo -e "${GREEN}✓${NC} $file (syntax OK)"
        else
            echo -e "${RED}✗${NC} $file (syntax error)"
        fi
    fi
done
echo ""

# Check if ExifTool is installed
echo "Checking dependencies:"
echo "--------------------------------------------------"
if command -v exiftool &> /dev/null; then
    version=$(exiftool -ver)
    echo -e "${GREEN}✓${NC} ExifTool installed (version $version)"
else
    echo -e "${YELLOW}⚠${NC} ExifTool not found (required for altitude checking)"
    echo "  Install: sudo apt-get install libimage-exiftool-perl"
fi

if command -v python3 &> /dev/null; then
    version=$(python3 --version)
    echo -e "${GREEN}✓${NC} Python installed ($version)"
else
    echo -e "${RED}✗${NC} Python not found"
fi
echo ""

echo "=================================================="
echo -e "${GREEN}Structure verification complete!${NC}"
echo "=================================================="
