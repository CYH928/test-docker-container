# 🧮 World's Best Calculator

A sophisticated, multi-functional calculator built with Python and Streamlit, featuring basic arithmetic, scientific functions, graphing capabilities, financial calculations, and unit conversions.

## ✨ Features

### 🔢 Basic Calculator
- Standard arithmetic operations (+, -, ×, ÷)
- Memory functions
- Real-time calculation history
- Beautiful, responsive UI

### 🔬 Scientific Calculator
- Trigonometric functions (sin, cos, tan)
- Logarithmic functions (log, ln)
- Mathematical constants (π, e)
- Square root and power operations

### 📊 Graphing Calculator
- Plot mathematical functions
- Interactive graphs with zoom and pan
- Data visualization capabilities
- Multiple function plotting

### 💰 Financial Calculator
- Compound interest calculator
- Loan payment calculator
- Investment growth analysis
- Interactive financial charts

### 🔄 Unit Converter
- Length, weight, temperature conversions
- Volume and area conversions
- Real-time conversion results

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd test-docker-container
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - Navigate to `http://localhost:8501`

## 🐳 Docker Deployment

### Local Docker Run

1. **Build the Docker image**
   ```bash
   docker build -t world-best-calculator .
   ```

2. **Run the container**
   ```bash
   docker run -p 8080:8080 world-best-calculator
   ```

3. **Access the application**
   - Open `http://localhost:8080`

## ☁️ Google Cloud Run Deployment

### Prerequisites

1. **Install Google Cloud CLI**
   ```bash
   # Follow instructions at: https://cloud.google.com/sdk/docs/install
   ```

2. **Authenticate with Google Cloud**
   ```bash
   gcloud auth login
   gcloud config set project YOUR_PROJECT_ID
   ```

3. **Enable required APIs**
   ```bash
   gcloud services enable cloudbuild.googleapis.com
   gcloud services enable run.googleapis.com
   ```

### Automated Deployment

1. **Update the deployment script**
   - Edit `deploy.sh`
   - Replace `your-project-id` with your actual GCP project ID

2. **Run the deployment script**
   ```bash
   ./deploy.sh
   ```

### Manual Deployment

1. **Build and push the image**
   ```bash
   docker build -t gcr.io/YOUR_PROJECT_ID/world-best-calculator .
   docker push gcr.io/YOUR_PROJECT_ID/world-best-calculator
   ```

2. **Deploy to Cloud Run**
   ```bash
   gcloud run deploy world-best-calculator \
     --image gcr.io/YOUR_PROJECT_ID/world-best-calculator \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --port 8080 \
     --memory 1Gi \
     --cpu 1
   ```

## 📁 Project Structure

```
test-docker-container/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── .dockerignore      # Docker ignore file
├── deploy.sh          # Deployment script
└── README.md          # This file
```

## 🛠️ Technology Stack

- **Backend**: Python 3.11
- **Framework**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: NumPy, Pandas
- **Containerization**: Docker
- **Deployment**: Google Cloud Run

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark Theme**: Modern, eye-friendly interface
- **Real-time Updates**: Instant calculation results
- **Interactive Charts**: Zoom, pan, and explore data
- **History Tracking**: Keep track of your calculations

## 🔧 Configuration

### Environment Variables

- `PYTHONUNBUFFERED=1`: Ensures Python output is displayed in real-time
- `PYTHONDONTWRITEBYTECODE=1`: Prevents Python from writing .pyc files

### Streamlit Configuration

The app runs with the following Streamlit settings:
- Port: 8080 (for Cloud Run compatibility)
- Headless mode: Enabled
- File watcher: Disabled (for production)
- Usage stats: Disabled

## 📊 Performance

- **Memory**: 1GB allocated
- **CPU**: 1 vCPU
- **Scaling**: Up to 100 concurrent instances
- **Timeout**: 300 seconds

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:

1. Check the Cloud Run logs:
   ```bash
   gcloud logs tail --follow --format="value(textPayload)"
   ```

2. Verify your Docker image locally:
   ```bash
   docker run -p 8080:8080 world-best-calculator
   ```

3. Ensure all prerequisites are met and APIs are enabled

## 🌟 Features Coming Soon

- [ ] Advanced 3D graphing
- [ ] Statistical analysis tools
- [ ] Currency converter with live rates
- [ ] Matrix calculator
- [ ] Programming mode (binary, hex, octal)
- [ ] Custom function definitions
- [ ] Export calculations to PDF

---

**Made with ❤️ and deployed on Google Cloud Run**
