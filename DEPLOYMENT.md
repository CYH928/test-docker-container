# 🚀 Complete Deployment Guide to Google Cloud Run

This guide will walk you through deploying the World's Best Calculator to Google Cloud Run and getting a live URL.

## 📋 Prerequisites

### 1. Google Cloud Account
- Create a Google Cloud account at [cloud.google.com](https://cloud.google.com)
- Create a new project or use an existing one
- Enable billing for your project

### 2. Install Google Cloud CLI
```bash
# On Ubuntu/Debian
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

# On macOS
brew install --cask google-cloud-sdk

# On Windows
# Download and install from: https://cloud.google.com/sdk/docs/install
```

### 3. Authenticate and Setup
```bash
# Login to Google Cloud
gcloud auth login

# Set your project ID (replace with your actual project ID)
export PROJECT_ID="your-project-id-here"
gcloud config set project $PROJECT_ID

# Verify setup
gcloud config list
```

## 🎯 Quick Deployment (Recommended)

### Option 1: Using the Enhanced Script

1. **Set your project ID**:
   ```bash
   export PROJECT_ID="your-actual-project-id"
   ```

2. **Run the deployment script**:
   ```bash
   ./deploy-enhanced.sh
   ```

The script will:
- ✅ Check all prerequisites
- ✅ Enable required APIs
- ✅ Build the Docker image
- ✅ Push to Google Container Registry
- ✅ Deploy to Cloud Run
- ✅ Provide you with the live URL

### Option 2: Manual Step-by-Step

1. **Enable required APIs**:
   ```bash
   gcloud services enable cloudbuild.googleapis.com
   gcloud services enable run.googleapis.com
   ```

2. **Build and push Docker image**:
   ```bash
   # Configure Docker authentication
   gcloud auth configure-docker
   
   # Build image
   docker build -t gcr.io/$PROJECT_ID/world-best-calculator .
   
   # Push image
   docker push gcr.io/$PROJECT_ID/world-best-calculator
   ```

3. **Deploy to Cloud Run**:
   ```bash
   gcloud run deploy world-best-calculator \
     --image gcr.io/$PROJECT_ID/world-best-calculator \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --port 8080 \
     --memory 1Gi \
     --cpu 1 \
     --max-instances 100 \
     --timeout 300
   ```

## 🌐 Expected Output

After successful deployment, you'll see:

```
🎉 Your calculator app is now live!
🔗 URL: https://world-best-calculator-xxxxx-uc.a.run.app

Service [world-best-calculator] revision [world-best-calculator-00001-xxx] has been deployed
and is serving 100 percent of traffic.
Service URL: https://world-best-calculator-xxxxx-uc.a.run.app
```

## 🔧 Configuration Details

Your deployed app will have:
- **Memory**: 1GB RAM
- **CPU**: 1 vCPU
- **Scaling**: 0-100 instances (auto-scaling)
- **Timeout**: 5 minutes
- **Port**: 8080
- **Region**: us-central1 (Iowa, USA)
- **Authentication**: None (public access)

## 📊 Monitoring and Management

### View Logs
```bash
gcloud logs tail --follow --format="value(textPayload)"
```

### View Service Details
```bash
gcloud run services describe world-best-calculator --region us-central1
```

### Update Service
```bash
gcloud run services update world-best-calculator \
  --memory 2Gi \
  --region us-central1
```

### Delete Service
```bash
gcloud run services delete world-best-calculator --region us-central1
```

### Access Cloud Console
Visit the [Google Cloud Run Console](https://console.cloud.google.com/run) to:
- View metrics and performance
- Monitor logs in real-time
- Configure autoscaling
- Set up custom domains
- Manage revisions

## 💰 Cost Estimation

Google Cloud Run pricing (as of 2024):
- **Free Tier**: 2 million requests/month, 400,000 GB-seconds/month
- **After Free Tier**: ~$0.40 per million requests + compute time
- **Typical Monthly Cost**: $0-5 for light usage, $10-50 for moderate usage

Your calculator app is lightweight and should easily fit within the free tier for personal use.

## 🛡️ Security Best Practices

1. **Enable IAM Authentication** (for internal use):
   ```bash
   gcloud run services update world-best-calculator \
     --no-allow-unauthenticated \
     --region us-central1
   ```

2. **Set up custom domain** with SSL:
   ```bash
   gcloud run domain-mappings create \
     --service world-best-calculator \
     --domain your-domain.com \
     --region us-central1
   ```

3. **Configure environment variables** for sensitive data:
   ```bash
   gcloud run services update world-best-calculator \
     --set-env-vars="SECRET_KEY=your-secret" \
     --region us-central1
   ```

## 🚨 Troubleshooting

### Common Issues

1. **Permission Denied**:
   ```bash
   # Ensure you have the required roles
   gcloud projects add-iam-policy-binding $PROJECT_ID \
     --member="user:your-email@example.com" \
     --role="roles/run.admin"
   ```

2. **API Not Enabled**:
   ```bash
   # Enable required APIs
   gcloud services enable cloudbuild.googleapis.com run.googleapis.com
   ```

3. **Docker Push Fails**:
   ```bash
   # Reconfigure Docker authentication
   gcloud auth configure-docker --quiet
   ```

4. **Service Won't Start**:
   - Check logs: `gcloud logs tail --follow`
   - Verify port 8080 is exposed in Dockerfile
   - Ensure app listens on 0.0.0.0, not localhost

### Getting Help

- **Google Cloud Run Documentation**: [cloud.google.com/run/docs](https://cloud.google.com/run/docs)
- **Community Support**: [stackoverflow.com/questions/tagged/google-cloud-run](https://stackoverflow.com/questions/tagged/google-cloud-run)
- **Issue Tracking**: Create issues in this repository

## 🎊 Success!

Once deployed, your World's Best Calculator will be:
- ✅ Accessible worldwide via HTTPS
- ✅ Auto-scaling based on demand
- ✅ Highly available with 99.95% uptime SLA
- ✅ Secured with Google's infrastructure
- ✅ Cost-effective with pay-per-use pricing

Share your calculator URL with friends and colleagues!

---

**Need help?** Feel free to open an issue or contact the development team.
