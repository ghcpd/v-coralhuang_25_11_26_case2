#!/usr/bin/env bash
###############################################################################
# Cross-Platform Setup Script for macOS/Linux
# Python Dependency Modernization Project
# Supports: macOS 11+, Ubuntu 20.04+, Debian 11+, RHEL 8+, Fedora 35+
###############################################################################

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print functions
print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

# Detect OS
detect_os() {
    if [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
        print_info "Detected: macOS"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="linux"
        if [ -f /etc/os-release ]; then
            . /etc/os-release
            DISTRO=$ID
            print_info "Detected: Linux ($NAME)"
        else
            DISTRO="unknown"
            print_info "Detected: Linux (Unknown distribution)"
        fi
    else
        OS="unknown"
        print_error "Unsupported operating system: $OSTYPE"
        exit 1
    fi
}

# Check Python version
check_python() {
    print_header "Checking Python Installation"
    
    if command -v python3.11 &> /dev/null; then
        PYTHON_CMD="python3.11"
    elif command -v python3.12 &> /dev/null; then
        PYTHON_CMD="python3.12"
    elif command -v python3.13 &> /dev/null; then
        PYTHON_CMD="python3.13"
    elif command -v python3 &> /dev/null; then
        PYTHON_VERSION=$($python3 --version 2>&1 | awk '{print $2}')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 10 ]; then
            PYTHON_CMD="python3"
        else
            print_error "Python 3.10+ required. Found: Python $PYTHON_VERSION"
            print_info "Please install Python 3.10 or higher"
            exit 1
        fi
    else
        print_error "Python 3 not found"
        print_info "Please install Python 3.10 or higher"
        exit 1
    fi
    
    PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
    print_success "Python $PYTHON_VERSION found ($PYTHON_CMD)"
}

# Install system dependencies
install_system_deps() {
    print_header "Installing System Dependencies"
    
    if [ "$OS" = "macos" ]; then
        # macOS
        if command -v brew &> /dev/null; then
            print_info "Installing PostgreSQL development files..."
            brew install postgresql || true
            print_success "System dependencies installed (macOS)"
        else
            print_warning "Homebrew not found. Please install PostgreSQL manually if needed."
        fi
        
    elif [ "$OS" = "linux" ]; then
        # Linux
        print_info "Installing build dependencies..."
        
        if [ "$DISTRO" = "ubuntu" ] || [ "$DISTRO" = "debian" ]; then
            sudo apt-get update
            sudo apt-get install -y \
                python3-dev \
                python3-venv \
                build-essential \
                libpq-dev \
                postgresql-client \
                redis-tools || true
            print_success "System dependencies installed (Debian/Ubuntu)"
            
        elif [ "$DISTRO" = "fedora" ] || [ "$DISTRO" = "rhel" ] || [ "$DISTRO" = "centos" ]; then
            sudo dnf install -y \
                python3-devel \
                gcc \
                gcc-c++ \
                postgresql-devel \
                redis || true
            print_success "System dependencies installed (Fedora/RHEL)"
            
        else
            print_warning "Unknown Linux distribution. You may need to install dependencies manually."
            print_info "Required: python3-dev, build-essential, libpq-dev"
        fi
    fi
}

# Create virtual environment
create_venv() {
    print_header "Creating Virtual Environment"
    
    if [ -d "venv" ]; then
        print_warning "Virtual environment already exists. Removing..."
        rm -rf venv
    fi
    
    $PYTHON_CMD -m venv venv
    print_success "Virtual environment created"
    
    # Activate virtual environment
    source venv/bin/activate
    print_success "Virtual environment activated"
    
    # Upgrade pip
    print_info "Upgrading pip..."
    pip install --upgrade pip setuptools wheel
    print_success "pip upgraded to latest version"
}

# Install Python dependencies
install_dependencies() {
    print_header "Installing Python Dependencies"
    
    if [ ! -f "requirements.txt" ]; then
        print_error "requirements.txt not found!"
        exit 1
    fi
    
    print_info "Installing packages from requirements.txt..."
    print_info "This may take several minutes..."
    
    pip install -r requirements.txt
    
    print_success "All Python dependencies installed"
    
    # Display installed versions
    echo ""
    print_info "Installed package versions:"
    pip list | grep -E "(Django|requests|pandas|numpy|scipy|psycopg2|celery|urllib3|pytest)" || true
}

# Run tests
run_tests() {
    print_header "Running Regression Tests"
    
    print_info "Running test suite..."
    
    if pytest test_regression.py -v --tb=short; then
        print_success "All tests passed!"
    else
        print_warning "Some tests failed or were skipped. Check output above."
    fi
}

# Display summary
display_summary() {
    print_header "Setup Complete!"
    
    echo ""
    print_success "Environment setup successful"
    echo ""
    print_info "To activate the virtual environment in the future, run:"
    echo "    source venv/bin/activate"
    echo ""
    print_info "To run tests:"
    echo "    pytest test_regression.py -v"
    echo "    pytest test_django_regression.py -v"
    echo ""
    print_info "To deactivate the virtual environment:"
    echo "    deactivate"
    echo ""
    print_info "Documentation:"
    echo "    - DEPENDENCY_ANALYSIS.md - Detailed CVE analysis"
    echo "    - UPGRADE_PLAN.md - Before/after upgrade details"
    echo "    - README.md - Project overview and instructions"
    echo ""
}

# Main execution
main() {
    echo ""
    print_header "Python Dependency Modernization Setup"
    print_info "Target: macOS/Linux"
    print_info "Date: $(date '+%Y-%m-%d %H:%M:%S')"
    echo ""
    
    detect_os
    check_python
    install_system_deps
    create_venv
    install_dependencies
    
    # Ask user if they want to run tests
    echo ""
    read -p "Run regression tests now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        run_tests
    else
        print_info "Tests skipped. Run 'pytest test_regression.py -v' later."
    fi
    
    display_summary
}

# Run main function
main

print_success "Setup script completed successfully!"
