#!/bin/bash

# Enhanced Google Cloud Run Deployment Script
# Author: AI Assistant
# Description: Deploys World's Best Calculator to Google Cloud Run

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration - UPDATE THESE VALUES
PROJECT_ID="${PROJECT_ID:-your-project-id}"  # Set this environment variable or replace here
SERVICE_NAME="world-best-calculator"
REGION="us-central1"
IMAGE_NAME="gcr.io/${PROJECT_ID}/${SERVICE_NAME}"
MAX_INSTANCES=100
MEMORY="1Gi"
CPU="1"
TIMEOUT="300"

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if command exists
check_command() {
    if ! command -v "$1" &> /dev/null; then
        print_error "$1 is not installed or not in PATH"
        return 1
    fi
}

# Function to check prerequisites
check_prerequisites() {
    print_status "Checking prerequisites..."
    
    # Check if Docker is installed
    if ! check_command "docker"; then
        print_error "Docker is required but not installed."
        echo "Please install Docker: https://docs.docker.com/get-docker/"
        exit 1
    fi
    
    # Check if gcloud is installed
    if ! check_command "gcloud"; then
        print_error "Google Cloud CLI is required but not installed."
        echo "Please install gcloud: https://cloud.google.com/sdk/docs/install"
        exit 1
    fi
    
    # Check if user is authenticated
    if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | head -n1 | grep -q "@"; then
        print_error "You are not authenticated with Google Cloud."
        echo "Please run: gcloud auth login"
        exit 1
    fi
    
    # Check if project ID is set
    if [ "$PROJECT_ID" = "your-project-id" ]; then
        print_error "Please set your PROJECT_ID in the script or as environment variable"
        echo "Example: export PROJECT_ID=my-project-123"
        exit 1
    fi
    
    print_success "All prerequisites satisfied!"
}

# Function to enable required APIs
enable_apis() {
    print_status "Enabling required Google Cloud APIs..."
    
    gcloud services enable cloudbuild.googleapis.com --project="$PROJECT_ID" || {
        print_error "Failed to enable Cloud Build API"
        exit 1
    }
    
    gcloud services enable run.googleapis.com --project="$PROJECT_ID" || {
        print_error "Failed to enable Cloud Run API"
        exit 1
    }
    
    print_success "APIs enabled successfully!"
}

# Function to build Docker image
build_image() {
    print_status "Building Docker image..."
    
    docker build -t "$IMAGE_NAME" . || {
        print_error "Docker build failed!"
        exit 1
    }
    
    print_success "Docker image built successfully!"
}

# Function to push image to registry
push_image() {
    print_status "Configuring Docker authentication..."
    gcloud auth configure-docker --quiet || {
        print_error "Failed to configure Docker authentication"
        exit 1
    }
    
    print_status "Pushing image to Google Container Registry..."
    docker push "$IMAGE_NAME" || {
        print_error "Docker push failed!"
        exit 1
    }
    
    print_success "Image pushed successfully!"
}

# Function to deploy to Cloud Run
deploy_service() {
    print_status "Deploying to Google Cloud Run..."
    
    gcloud run deploy "$SERVICE_NAME" \
        --image "$IMAGE_NAME" \
        --platform managed \
        --region "$REGION" \
        --allow-unauthenticated \
        --port 8080 \
        --memory "$MEMORY" \
        --cpu "$CPU" \
        --max-instances "$MAX_INSTANCES" \
        --timeout "$TIMEOUT" \
        --set-env-vars="PYTHONUNBUFFERED=1" \
        --project="$PROJECT_ID" || {
        print_error "Cloud Run deployment failed!"
        exit 1
    }
    
    print_success "Deployment completed successfully!"
}

# Function to get service URL
get_service_url() {
    SERVICE_URL=$(gcloud run services describe "$SERVICE_NAME" \
        --platform managed \
        --region "$REGION" \
        --project="$PROJECT_ID" \
        --format 'value(status.url)' 2>/dev/null)
    
    if [ -n "$SERVICE_URL" ]; then
        echo ""
        echo "🎉 Your calculator app is now live!"
        echo "🔗 URL: $SERVICE_URL"
        echo ""
        
        # Try to open the URL in browser
        if command -v xdg-open &> /dev/null; then
            print_status "Opening app in browser..."
            xdg-open "$SERVICE_URL" 2>/dev/null || true
        elif command -v open &> /dev/null; then
            print_status "Opening app in browser..."
            open "$SERVICE_URL" 2>/dev/null || true
        fi
    else
        print_warning "Could not retrieve service URL"
    fi
}

# Function to show management commands
show_management_commands() {
    echo ""
    echo "📊 Useful management commands:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📋 View service details:"
    echo "   gcloud run services describe $SERVICE_NAME --region $REGION --project $PROJECT_ID"
    echo ""
    echo "📊 View logs:"
    echo "   gcloud logs tail --follow --format='value(textPayload)' --project $PROJECT_ID"
    echo ""
    echo "🔄 Update service:"
    echo "   gcloud run services update $SERVICE_NAME --region $REGION --project $PROJECT_ID"
    echo ""
    echo "🗑️  Delete service:"
    echo "   gcloud run services delete $SERVICE_NAME --region $REGION --project $PROJECT_ID"
    echo ""
    echo "📈 View metrics:"
    echo "   https://console.cloud.google.com/run/detail/$REGION/$SERVICE_NAME/metrics?project=$PROJECT_ID"
    echo ""
    echo "⚙️  Service configuration:"
    echo "   - Region: $REGION"
    echo "   - Memory: $MEMORY"
    echo "   - CPU: $CPU"
    echo "   - Max instances: $MAX_INSTANCES"
    echo "   - Timeout: ${TIMEOUT}s"
}

# Main execution
main() {
    echo "🚀 Starting deployment to Google Cloud Run..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📦 Project: $PROJECT_ID"
    echo "🏷️  Service: $SERVICE_NAME"
    echo "🌍 Region: $REGION"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    
    check_prerequisites
    enable_apis
    build_image
    push_image
    deploy_service
    get_service_url
    show_management_commands
    
    echo ""
    print_success "🎊 Deployment completed successfully!"
}

# Run main function
main "$@"
