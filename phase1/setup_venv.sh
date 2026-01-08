#!/bin/bash

# Setup virtual environments for backend and database

echo "=========================================="
echo "Text2SQL - Virtual Environment Setup"
echo "=========================================="
echo ""

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $PYTHON_VERSION"
echo ""

if [ ! -d "backend" ] || [ ! -d "database" ]; then
    echo "❌ Error: Run from phase1 directory"
    exit 1
fi

create_venv() {
    local dir=$1
    local name=$2
    
    echo "Setting up $name virtual environment..."
    cd $dir
    
    if [ -d "venv" ]; then
        rm -rf venv
    fi
    
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip --quiet
    
    if [ -f "requirements.txt" ]; then
        pip install -r requirements.txt --quiet
        echo "  ✓ Dependencies installed"
    fi
    
    deactivate
    cd ..
    echo "  ✓ $name setup complete"
    echo ""
}

create_venv "backend" "Backend"
create_venv "database" "Database"

echo "=========================================="
echo "✓ Virtual Environment Setup Complete!"
echo "=========================================="
echo ""
