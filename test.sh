#!/bin/bash

# Test Script for World's Best Calculator
# This script tests the application locally before deployment

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_status() {
    echo -e "${BLUE}[TEST]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[PASS]${NC} $1"
}

print_error() {
    echo -e "${RED}[FAIL]${NC} $1"
}

# Test 1: Check if all required files exist
test_files() {
    print_status "Testing required files..."
    
    files=("app.py" "requirements.txt" "Dockerfile" ".dockerignore")
    for file in "${files[@]}"; do
        if [ -f "$file" ]; then
            print_success "✓ $file exists"
        else
            print_error "✗ $file missing"
            return 1
        fi
    done
}

# Test 2: Check Python syntax
test_python_syntax() {
    print_status "Testing Python syntax..."
    
    if python -m py_compile app.py; then
        print_success "✓ Python syntax is valid"
    else
        print_error "✗ Python syntax errors found"
        return 1
    fi
}

# Test 3: Check if requirements can be installed
test_requirements() {
    print_status "Testing requirements installation..."
    
    if python -m pip install --dry-run -r requirements.txt > /dev/null 2>&1; then
        print_success "✓ Requirements are valid"
    else
        print_error "✗ Requirements installation would fail"
        return 1
    fi
}

# Test 4: Test Docker build
test_docker_build() {
    print_status "Testing Docker build..."
    
    if docker build -t test-calculator . > /dev/null 2>&1; then
        print_success "✓ Docker build successful"
        # Cleanup
        docker rmi test-calculator > /dev/null 2>&1 || true
    else
        print_error "✗ Docker build failed"
        return 1
    fi
}

# Test 5: Check Streamlit app structure
test_streamlit_structure() {
    print_status "Testing Streamlit app structure..."
    
    # Check if app.py contains required Streamlit components
    if grep -q "import streamlit" app.py && \
       grep -q "st.set_page_config" app.py && \
       grep -q "st.header\|st.title" app.py; then
        print_success "✓ Streamlit structure is valid"
    else
        print_error "✗ Missing required Streamlit components"
        return 1
    fi
}

# Test 6: Check port configuration
test_port_config() {
    print_status "Testing port configuration..."
    
    if grep -q "8080" Dockerfile; then
        print_success "✓ Port 8080 configured in Dockerfile"
    else
        print_error "✗ Port 8080 not found in Dockerfile"
        return 1
    fi
}

# Test 7: Security scan (basic)
test_security() {
    print_status "Running basic security checks..."
    
    # Check for common security issues
    issues=0
    
    # Check for hardcoded secrets (more specific patterns)
    if grep -r -i "password\s*=\|secret\s*=\|api_key\s*=\|token\s*=" app.py > /dev/null 2>&1; then
        print_error "⚠️  Potential hardcoded secrets found"
        issues=$((issues + 1))
    fi
    
    # Check for dangerous eval() usage (not in comments)
    if grep -v "^[[:space:]]*#" app.py | grep -v "safe_eval\|instead of eval" | grep "eval(" > /dev/null 2>&1; then
        print_error "⚠️  Dangerous eval() usage found"
        issues=$((issues + 1))
    fi
    
    if [ $issues -eq 0 ]; then
        print_success "✓ Basic security checks passed"
    else
        print_error "✗ $issues security issues found"
        return 1
    fi
}

# Test 8: Performance check
test_performance() {
    print_status "Checking performance considerations..."
    
    # Check file sizes
    app_size=$(wc -c < app.py)
    if [ $app_size -gt 100000 ]; then  # 100KB
        print_error "⚠️  app.py is quite large ($app_size bytes)"
    else
        print_success "✓ App size is reasonable"
    fi
    
    # Check for heavy imports
    if grep -q "tensorflow\|torch\|scipy" requirements.txt; then
        print_error "⚠️  Heavy ML libraries detected - consider optimization"
    else
        print_success "✓ No heavy dependencies detected"
    fi
}

# Run all tests
run_all_tests() {
    echo "🧪 Running comprehensive tests for World's Best Calculator"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    test_count=0
    pass_count=0
    
    tests=(
        "test_files"
        "test_python_syntax"
        "test_requirements"
        "test_streamlit_structure"
        "test_port_config"
        "test_security"
        "test_performance"
        "test_docker_build"
    )
    
    for test in "${tests[@]}"; do
        test_count=$((test_count + 1))
        if $test; then
            pass_count=$((pass_count + 1))
        fi
        echo ""
    done
    
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📊 Test Results: $pass_count/$test_count tests passed"
    
    if [ $pass_count -eq $test_count ]; then
        print_success "🎉 All tests passed! Ready for deployment."
        echo ""
        echo "Next steps:"
        echo "1. Set your PROJECT_ID: export PROJECT_ID=your-project-id"
        echo "2. Run deployment: ./deploy-enhanced.sh"
        return 0
    else
        print_error "❌ Some tests failed. Please fix issues before deployment."
        return 1
    fi
}

# Main execution
if [ "${BASH_SOURCE[0]}" == "${0}" ]; then
    run_all_tests
fi
