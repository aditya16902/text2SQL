#!/bin/bash

# Text2SQL - Stop Script

echo "=========================================="
echo "Text2SQL - Stopping Servers"
echo "=========================================="
echo ""

if [ ! -f ".backend.pid" ] && [ ! -f ".frontend.pid" ]; then
    echo "⚠️  No running services found"
    exit 0
fi

# Stop backend
if [ -f ".backend.pid" ]; then
    BACKEND_PID=$(cat .backend.pid)
    if kill -0 $BACKEND_PID 2>/dev/null; then
        echo "Stopping Backend (PID: $BACKEND_PID)..."
        kill $BACKEND_PID 2>/dev/null
        echo "✓ Backend stopped"
    else
        echo "⚠️  Backend already stopped"
    fi
    rm .backend.pid
fi

# Stop frontend
if [ -f ".frontend.pid" ]; then
    FRONTEND_PID=$(cat .frontend.pid)
    if kill -0 $FRONTEND_PID 2>/dev/null; then
        echo "Stopping Frontend (PID: $FRONTEND_PID)..."
        kill $FRONTEND_PID 2>/dev/null
        echo "✓ Frontend stopped"
    else
        echo "⚠️  Frontend already stopped"
    fi
    rm .frontend.pid
fi

echo ""
echo "=========================================="
echo "✓ All services stopped"
echo "=========================================="
echo ""
