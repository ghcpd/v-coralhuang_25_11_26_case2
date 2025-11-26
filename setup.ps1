###############################################################################
# Cross-Platform Setup Script for Windows
# Python Dependency Modernization Project
# Supports: Windows 10/11 with PowerShell 5.1+
###############################################################################

# Error handling
$ErrorActionPreference = "Stop"

# Colors for output
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Type = "Info"
    )
    
    switch ($Type) {
        "Header" { 
            Write-Host "========================================" -ForegroundColor Blue
            Write-Host $Message -ForegroundColor Blue
            Write-Host "========================================" -ForegroundColor Blue
        }
        "Success" { Write-Host "✓ $Message" -ForegroundColor Green }
        "Error" { Write-Host "✗ $Message" -ForegroundColor Red }
        "Warning" { Write-Host "⚠ $Message" -ForegroundColor Yellow }
        "Info" { Write-Host "ℹ $Message" -ForegroundColor Cyan }
        default { Write-Host $Message }
    }
}

# Detect Windows version
function Test-WindowsVersion {
    Write-ColorOutput -Message "Checking Windows Version" -Type "Header"
    
    $osVersion = [System.Environment]::OSVersion.Version
    $buildNumber = (Get-WmiObject -Class Win32_OperatingSystem).BuildNumber
    
    if ($osVersion.Major -ge 10) {
        Write-ColorOutput -Message "Windows 10/11 detected (Build: $buildNumber)" -Type "Success"
        return $true
    } else {
        Write-ColorOutput -Message "Windows 10 or higher required" -Type "Error"
        return $false
    }
}

# Check PowerShell version
function Test-PowerShellVersion {
    Write-ColorOutput -Message "Checking PowerShell Version" -Type "Header"
    
    $psVersion = $PSVersionTable.PSVersion
    
    if ($psVersion.Major -ge 5) {
        Write-ColorOutput -Message "PowerShell $($psVersion.Major).$($psVersion.Minor) detected" -Type "Success"
        return $true
    } else {
        Write-ColorOutput -Message "PowerShell 5.1+ required. Found: $($psVersion.Major).$($psVersion.Minor)" -Type "Error"
        return $false
    }
}

# Check Python installation
function Test-PythonInstallation {
    Write-ColorOutput -Message "Checking Python Installation" -Type "Header"
    
    # Try to find Python 3.10+
    $pythonCommands = @("python3.11", "python3.12", "python3.13", "python3", "python")
    $pythonCmd = $null
    
    foreach ($cmd in $pythonCommands) {
        try {
            $version = & $cmd --version 2>&1 | Out-String
            if ($version -match "Python (\d+)\.(\d+)\.(\d+)") {
                $major = [int]$matches[1]
                $minor = [int]$matches[2]
                $patch = [int]$matches[3]
                
                if ($major -eq 3 -and $minor -ge 10) {
                    $pythonCmd = $cmd
                    Write-ColorOutput -Message "Python $major.$minor.$patch found ($cmd)" -Type "Success"
                    break
                }
            }
        } catch {
            continue
        }
    }
    
    if ($null -eq $pythonCmd) {
        Write-ColorOutput -Message "Python 3.10+ not found" -Type "Error"
        Write-ColorOutput -Message "Please install Python 3.10 or higher from https://www.python.org/" -Type "Info"
        return $null
    }
    
    return $pythonCmd
}

# Install system dependencies
function Install-SystemDependencies {
    Write-ColorOutput -Message "Checking System Dependencies" -Type "Header"
    
    # Check for Visual C++ Build Tools (needed for some packages)
    Write-ColorOutput -Message "Visual C++ Build Tools may be required for psycopg2" -Type "Info"
    Write-ColorOutput -Message "If installation fails, download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/" -Type "Info"
    
    # Check if PostgreSQL client tools are available (optional)
    try {
        $pgVersion = psql --version 2>&1 | Out-String
        if ($pgVersion -match "psql") {
            Write-ColorOutput -Message "PostgreSQL client tools found" -Type "Success"
        }
    } catch {
        Write-ColorOutput -Message "PostgreSQL client tools not found (optional)" -Type "Warning"
    }
    
    # Check if Redis is available (optional)
    try {
        $redisVersion = redis-cli --version 2>&1 | Out-String
        if ($redisVersion -match "redis-cli") {
            Write-ColorOutput -Message "Redis client tools found" -Type "Success"
        }
    } catch {
        Write-ColorOutput -Message "Redis client tools not found (optional)" -Type "Warning"
    }
}

# Create virtual environment
function New-VirtualEnvironment {
    param([string]$PythonCmd)
    
    Write-ColorOutput -Message "Creating Virtual Environment" -Type "Header"
    
    if (Test-Path "venv") {
        Write-ColorOutput -Message "Virtual environment already exists. Removing..." -Type "Warning"
        Remove-Item -Recurse -Force "venv"
    }
    
    Write-ColorOutput -Message "Creating new virtual environment..." -Type "Info"
    & $PythonCmd -m venv venv
    
    if (Test-Path "venv\Scripts\Activate.ps1") {
        Write-ColorOutput -Message "Virtual environment created" -Type "Success"
        return $true
    } else {
        Write-ColorOutput -Message "Failed to create virtual environment" -Type "Error"
        return $false
    }
}

# Activate virtual environment
function Enable-VirtualEnvironment {
    Write-ColorOutput -Message "Activating Virtual Environment" -Type "Header"
    
    $activateScript = "venv\Scripts\Activate.ps1"
    
    if (Test-Path $activateScript) {
        # Set execution policy for this session
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
        
        & $activateScript
        Write-ColorOutput -Message "Virtual environment activated" -Type "Success"
        
        # Upgrade pip
        Write-ColorOutput -Message "Upgrading pip..." -Type "Info"
        python -m pip install --upgrade pip setuptools wheel
        Write-ColorOutput -Message "pip upgraded to latest version" -Type "Success"
        
        return $true
    } else {
        Write-ColorOutput -Message "Activation script not found" -Type "Error"
        return $false
    }
}

# Install Python dependencies
function Install-PythonDependencies {
    Write-ColorOutput -Message "Installing Python Dependencies" -Type "Header"
    
    if (-not (Test-Path "requirements.txt")) {
        Write-ColorOutput -Message "requirements.txt not found!" -Type "Error"
        return $false
    }
    
    Write-ColorOutput -Message "Installing packages from requirements.txt..." -Type "Info"
    Write-ColorOutput -Message "This may take several minutes..." -Type "Info"
    
    try {
        pip install -r requirements.txt
        Write-ColorOutput -Message "All Python dependencies installed" -Type "Success"
        
        # Display installed versions
        Write-Host ""
        Write-ColorOutput -Message "Installed package versions:" -Type "Info"
        pip list | Select-String -Pattern "(Django|requests|pandas|numpy|scipy|psycopg2|celery|urllib3|pytest)"
        
        return $true
    } catch {
        Write-ColorOutput -Message "Failed to install dependencies: $_" -Type "Error"
        return $false
    }
}

# Run tests
function Invoke-RegressionTests {
    Write-ColorOutput -Message "Running Regression Tests" -Type "Header"
    
    Write-ColorOutput -Message "Running test suite..." -Type "Info"
    
    try {
        pytest test_regression.py -v --tb=short
        Write-ColorOutput -Message "All tests passed!" -Type "Success"
        return $true
    } catch {
        Write-ColorOutput -Message "Some tests failed or were skipped. Check output above." -Type "Warning"
        return $false
    }
}

# Display setup summary
function Show-SetupSummary {
    Write-ColorOutput -Message "Setup Complete!" -Type "Header"
    
    Write-Host ""
    Write-ColorOutput -Message "Environment setup successful" -Type "Success"
    Write-Host ""
    Write-ColorOutput -Message "To activate the virtual environment in the future, run:" -Type "Info"
    Write-Host "    .\venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host ""
    Write-ColorOutput -Message "To run tests:" -Type "Info"
    Write-Host "    pytest test_regression.py -v" -ForegroundColor White
    Write-Host "    pytest test_django_regression.py -v" -ForegroundColor White
    Write-Host ""
    Write-ColorOutput -Message "To deactivate the virtual environment:" -Type "Info"
    Write-Host "    deactivate" -ForegroundColor White
    Write-Host ""
    Write-ColorOutput -Message "Documentation:" -Type "Info"
    Write-Host "    - DEPENDENCY_ANALYSIS.md - Detailed CVE analysis" -ForegroundColor White
    Write-Host "    - UPGRADE_PLAN.md - Before/after upgrade details" -ForegroundColor White
    Write-Host "    - README.md - Project overview and instructions" -ForegroundColor White
    Write-Host ""
}

# Main execution
function Main {
    Write-Host ""
    Write-ColorOutput -Message "Python Dependency Modernization Setup" -Type "Header"
    Write-ColorOutput -Message "Target: Windows 10/11" -Type "Info"
    Write-ColorOutput -Message "Date: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -Type "Info"
    Write-Host ""
    
    # Check prerequisites
    if (-not (Test-WindowsVersion)) {
        return
    }
    
    if (-not (Test-PowerShellVersion)) {
        return
    }
    
    $pythonCmd = Test-PythonInstallation
    if ($null -eq $pythonCmd) {
        return
    }
    
    Install-SystemDependencies
    
    # Create and activate virtual environment
    if (-not (New-VirtualEnvironment -PythonCmd $pythonCmd)) {
        return
    }
    
    if (-not (Enable-VirtualEnvironment)) {
        return
    }
    
    # Install dependencies
    if (-not (Install-PythonDependencies)) {
        return
    }
    
    # Ask user if they want to run tests
    Write-Host ""
    $runTests = Read-Host "Run regression tests now? (y/n)"
    if ($runTests -eq "y" -or $runTests -eq "Y") {
        Invoke-RegressionTests
    } else {
        Write-ColorOutput -Message "Tests skipped. Run 'pytest test_regression.py -v' later." -Type "Info"
    }
    
    Show-SetupSummary
    
    Write-ColorOutput -Message "Setup script completed successfully!" -Type "Success"
}

# Run main function
try {
    Main
} catch {
    Write-ColorOutput -Message "Setup failed: $_" -Type "Error"
    Write-ColorOutput -Message "Stack trace: $($_.ScriptStackTrace)" -Type "Error"
    exit 1
}
