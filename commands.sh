#!/bin/bash
#
# Common Commands for Multi Altitude Check Project
# Quick reference for development and usage
#

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_section() {
    echo -e "\n${BLUE}═══════════════════════════════════════════════════${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}═══════════════════════════════════════════════════${NC}\n"
}

print_command() {
    echo -e "${GREEN}$1${NC}"
    echo "  $2"
    echo ""
}

# Main menu
echo -e "${YELLOW}"
echo "╔══════════════════════════════════════════════════════════╗"
echo "║     Multi Altitude Check - Common Commands              ║"
echo "╔══════════════════════════════════════════════════════════╝"
echo -e "${NC}"

print_section "📚 DOCUMENTATION"
print_command "cat README.md" "Main documentation"
print_command "cat QUICKSTART.md" "Quick start guide"
print_command "cat docs/usage_examples.md" "Usage examples"
print_command "cat docs/api_reference.md" "API reference"
print_command "cat SUMMARY.md" "Project reorganization summary"

print_section "🔧 SETUP & INSTALLATION"
print_command "pip install -r requirements.txt" "Install dependencies"
print_command "pip install -e ." "Install package in development mode"
print_command "./verify_structure.sh" "Verify project structure"

print_section "🚀 USAGE - Altitude Checker"
print_command "python -m src.altitude_checker /path/to/images" "Check altitude (basic)"
print_command "python -m src.altitude_checker /path/to/images --threshold 15" "Custom threshold"
print_command "python -m src.altitude_checker /path/to/images --output report.csv" "Save CSV report"
print_command "python -m src.altitude_checker /path/to/images --output report.json --format json" "Save JSON report"
print_command "python -m src.altitude_checker /path/to/images --verbose" "Verbose mode"

print_section "📁 USAGE - Multispectral Organizer"
print_command "python -m src.multispectral_organizer ." "Organize current directory"
print_command "python -m src.multispectral_organizer /path/to/data" "Organize specific directory"
print_command "python -m src.multispectral_organizer /path/to/data --preserve-source" "Copy instead of move"
print_command "python -m src.multispectral_organizer . --calibration-range 1 15" "Custom calibration range"
print_command "python -m src.multispectral_organizer /path/to/data --verbose" "Verbose mode"

print_section "💡 USAGE - Examples"
print_command "python examples/sample_workflow.py /path/to/data" "Complete workflow"
print_command "python examples/sample_workflow.py /parent/dir --batch" "Batch process multiple datasets"

print_section "🧪 TESTING"
print_command "pytest tests/" "Run all tests"
print_command "pytest tests/ -v" "Run tests (verbose)"
print_command "pytest tests/test_altitude_checker.py" "Test altitude checker"
print_command "pytest tests/test_organizer.py" "Test organizer"
print_command "pytest --cov=src tests/" "Run with coverage"
print_command "pytest --cov=src --cov-report=html tests/" "Generate HTML coverage report"

print_section "🎨 CODE QUALITY"
print_command "flake8 src/ tests/" "Check code style"
print_command "mypy src/" "Type checking"
print_command "black src/ tests/" "Format code (if black installed)"

print_section "🔍 DEVELOPMENT"
print_command "python -m src.altitude_checker --help" "Show altitude checker help"
print_command "python -m src.multispectral_organizer --help" "Show organizer help"
print_command "python -c 'from src.altitude_checker import AltitudeChecker; help(AltitudeChecker)'" "Python API help"

print_section "📦 PACKAGE MANAGEMENT"
print_command "python setup.py sdist bdist_wheel" "Build distribution"
print_command "pip install dist/*.tar.gz" "Install from tarball"
print_command "pip uninstall multi_altitude_check" "Uninstall package"

print_section "🔄 GIT OPERATIONS"
print_command "git status" "Check status"
print_command "git add ." "Stage all changes"
print_command "git commit -m 'message'" "Commit changes"
print_command "git log --oneline --graph" "View commit history"

print_section "🐛 DEBUGGING"
print_command "python -m pdb -m src.altitude_checker /path" "Debug altitude checker"
print_command "python -m pdb examples/sample_workflow.py /path" "Debug workflow"
print_command "cat multispectral_organizer.log" "View organizer log"

print_section "📊 PROJECT INFO"
print_command "find . -name '*.py' | xargs wc -l" "Count lines of Python code"
print_command "ls -lR src/ tests/ examples/" "List all source files"
print_command "./verify_structure.sh" "Verify complete structure"

echo -e "${YELLOW}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}For more information, see README.md and QUICKSTART.md${NC}"
echo -e "${YELLOW}═══════════════════════════════════════════════════════════${NC}"
echo ""
