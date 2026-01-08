#!/bin/bash

# Setup .env file from template

echo "=========================================="
echo "Text2SQL - Environment Setup"
echo "=========================================="
echo ""

if [ ! -f ".env.example" ]; then
    echo "❌ Error: .env.example not found"
    exit 1
fi

if [ -f ".env" ]; then
    echo "⚠️  .env file already exists"
    read -p "   Overwrite? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

cp .env.example .env

echo "✓ Created .env file"
echo ""
echo "Next steps:"
echo "1. Edit .env file: nano .env"
echo "2. Add your RDS endpoint and passwords"
echo "3. Add your API keys"
echo ""
