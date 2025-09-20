#!/bin/bash

echo "🧪 Running Sweet Shop Management System Tests"
echo "=============================================="

# Check if we're in the right directory
if [ ! -f "docker-compose.yml" ]; then
    echo "❌ Please run this script from the project root directory"
    exit 1
fi

# Function to run backend tests
run_backend_tests() {
    echo "🔧 Running Backend Tests..."
    cd backend
    
    # Check if virtual environment exists
    if [ ! -d "venv" ]; then
        echo "📦 Creating virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    echo "📥 Installing backend dependencies..."
    pip install -r requirements.txt
    
    # Run tests
    echo "🧪 Running backend tests..."
    pytest -v
    
    cd ..
    echo "✅ Backend tests completed"
}

# Function to run frontend tests
run_frontend_tests() {
    echo "🎨 Running Frontend Tests..."
    cd frontend
    
    # Install dependencies
    echo "📥 Installing frontend dependencies..."
    npm install
    
    # Run tests
    echo "🧪 Running frontend tests..."
    npm test -- --coverage --watchAll=false
    
    cd ..
    echo "✅ Frontend tests completed"
}

# Function to run integration tests
run_integration_tests() {
    echo "🔗 Running Integration Tests..."
    
    # Start services
    echo "🚀 Starting services with Docker Compose..."
    docker-compose up -d mongodb backend
    
    # Wait for services to be ready
    echo "⏳ Waiting for services to be ready..."
    sleep 10
    
    # Run backend tests against running services
    cd backend
    source venv/bin/activate
    pytest tests/ -v
    cd ..
    
    # Stop services
    echo "🛑 Stopping services..."
    docker-compose down
    
    echo "✅ Integration tests completed"
}

# Main execution
case "${1:-all}" in
    "backend")
        run_backend_tests
        ;;
    "frontend")
        run_frontend_tests
        ;;
    "integration")
        run_integration_tests
        ;;
    "all")
        run_backend_tests
        run_frontend_tests
        run_integration_tests
        ;;
    *)
        echo "Usage: $0 [backend|frontend|integration|all]"
        echo "  backend     - Run only backend tests"
        echo "  frontend    - Run only frontend tests"
        echo "  integration - Run only integration tests"
        echo "  all         - Run all tests (default)"
        exit 1
        ;;
esac

echo ""
echo "🎉 All tests completed successfully!"
