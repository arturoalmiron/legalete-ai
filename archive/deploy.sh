#!/bin/bash
# Deployment script for LawGlance Civil Law Edition

echo "🚀 Deploying LawGlance Civil Law Edition"

# Build Docker image
echo "📦 Building Docker image..."
docker build -t lawglance-civil-law .

# Tag for different registries
docker tag lawglance-civil-law:latest your-registry/lawglance-civil-law:latest

echo "✅ Build complete!"
echo "📋 Next steps:"
echo "1. Push to registry: docker push your-registry/lawglance-civil-law:latest"
echo "2. Deploy to cloud platform of choice"
echo "3. Set environment variables (GOOGLE_API_KEY, API_PROVIDER)"

# Example cloud deployments
echo ""
echo "🌐 Cloud Deployment Examples:"
echo ""
echo "Heroku:"
echo "heroku container:push web -a your-app-name"
echo "heroku container:release web -a your-app-name"
echo ""
echo "AWS ECS/Fargate:"
echo "aws ecs create-service --cluster your-cluster --service-name lawglance-civil"
echo ""
echo "Google Cloud Run:"
echo "gcloud run deploy lawglance-civil --image your-registry/lawglance-civil-law:latest"
