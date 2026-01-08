#!/bin/bash

# Text2SQL - Start Script

echo "=========================================="
echo "Text2SQL - Starting Servers"
echo "=========================================="
echo ""

if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Error: Run from phase1 directory"
    exit 1
fi

# Check for .env
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found"
    echo "   Run: ./setup_env.sh"
    exit 1
fi

# Check venv
if [ ! -d "backend/venv" ]; then
    echo "⚠️  Warning: Virtual environment not found"
    echo "   Run: ./setup_venv.sh"
    exit 1
fi

# Check ports
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null 2>&1; then
        return 0
    else
        return 1
    fi
}

if check_port 8080; then
    echo "⚠️  Port 8080 already in use"
    exit 1
fi

if check_port 3000; then
    echo "⚠️  Port 3000 already in use"
    exit 1
fi

echo "Starting services..."
echo ""

# Start backend
echo "Starting Backend (port 8080)..."
PYTHON_CMD="$(pwd)/backend/venv/bin/python"

cd backend
$PYTHON_CMD main.py > ../logs/backend.log 2>&1 &
BACKEND_PID=$!
cd ..

sleep 3

if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo "❌ Backend failed to start"
    echo ""
    echo "Last 20 lines of log:"
    tail -20 logs/backend.log
    exit 1
fi

echo "✓ Backend started (PID: $BACKEND_PID)"

# Start frontend
echo "Starting Frontend (port 3000)..."
cd frontend
python3 server.py > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

sleep 2

if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo "❌ Frontend failed to start"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo "✓ Frontend started (PID: $FRONTEND_PID)"

echo ""
echo "=========================================="
echo "✓ Text2SQL is running!"
echo "=========================================="
echo ""
echo "URLs:"
echo "  Frontend: http://localhost:3000"
echo "  Backend:  http://localhost:8080"
echo "  API Docs: http://localhost:8080/docs"
echo ""
echo "Logs:"
echo "  tail -f logs/backend.log"
echo "  tail -f logs/frontend.log"
echo ""
echo "To stop: ./stop.sh"
echo ""

# Save PIDs
echo "$BACKEND_PID" > .backend.pid
echo "$FRONTEND_PID" > .frontend.pid

# Wait
trap 'echo "" && echo "Servers running. Use ./stop.sh to stop."' INT
sleep infinity
