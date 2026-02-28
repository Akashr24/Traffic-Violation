# ⚡ QUICK START GUIDE

## 5-Minute Local Setup

### Prerequisites
```bash
# Install Python 3.10+
python --version

# Install Node.js 16+
node --version

# Install Docker
docker --version
```

### Clone & Setup Backend
```bash
cd d:\Traffic-violation

# Install Python dependencies
pip install -r requirements.txt

# Start backend API
uvicorn backend.main:app --reload
# ✅ Backend running at http://localhost:8000
```

### Setup Frontend (New Terminal)
```bash
cd frontend

# Install dependencies
npm install

# Start React app
npm start
# ✅ Frontend running at http://localhost:3000
```

### Docker Compose (All-in-One)
```bash
# Start everything
docker-compose up

# Access:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# Nginx: http://localhost
# Swagger Docs: http://localhost:8000/docs
```

---

## API Endpoints (Quick Reference)

```bash
# Health Check
GET http://localhost:8000/

# Report Violation
POST http://localhost:8000/violation?plate=ABC123&type=red-light

# Get Congestion Prediction
GET http://localhost:8000/predict

# RAG Chat
GET http://localhost:8000/chat?q=What+is+red+light+violation+fine?
```

### Test with curl
```bash
# Health check
curl http://localhost:8000/

# Report violation
curl -X POST "http://localhost:8000/violation?plate=ABC123&type=red-light"

# Get prediction
curl http://localhost:8000/predict

# Chat
curl "http://localhost:8000/chat?q=What%20is%20red%20light%20violation%20fine"
```

---

## Dashboard Features (30s Tour)

1. **Dashboard Tab** - System status + violations overview
2. **Vehicle Detections** - Real-time YOLO detections
3. **Congestion** - LSTM predictions + graphs
4. **Violations** - Complete violation history
5. **AI Chat** - RAG-powered Q&A

---

## Training YOLO Model

```bash
cd yolo_training

# Train model (requires GPU)
python advanced_training.py --mode train --epochs 100 --batch-size 16

# Test on image
python advanced_training.py --mode test --image path/to/image.jpg

# Test on video
python advanced_training.py --mode test --video path/to/video.mp4

# Export model
python advanced_training.py --mode export
```

---

## AWS Deployment (10 Minutes)

```bash
# 1. Configure AWS credentials
aws configure

# 2. Create and push Docker images to ECR
bash aws/scripts/build-push-ecr.sh

# 3. Deploy with CloudFormation
bash aws/scripts/deploy.sh

# 4. OR Deploy with Terraform
cd aws/terraform
terraform init
terraform apply -var-file="prod.tfvars"

# 5. Get outputs
aws cloudformation describe-stacks \
    --stack-name traffic-system-prod \
    --query 'Stacks[0].Outputs' \
    --output table
```

---

## Useful Commands

### View Logs
```bash
# Backend logs
docker logs traffic-backend -f

# Frontend logs
docker logs traffic-frontend -f

# All services
docker-compose logs -f
```

### Database Access
```bash
# Connect to PostgreSQL
psql -h localhost -U traffic_user -d traffic_db

# View violations
SELECT * FROM violations LIMIT 10;
```

### Testing
```bash
# Backend tests
pytest

# Frontend tests
npm test

# Coverage report
pytest --cov=.
```

---

## Environment Variables

### Backend (.env)
```bash
DATABASE_URL=postgresql://traffic_user:password@localhost:5432/traffic_db
REDIS_URL=redis://localhost:6379
ENVIRONMENT=development
DEBUG=true
```

### Frontend (.env)
```bash
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENVIRONMENT=development
```

---

## Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Kill process
taskkill /PID <PID> /F

# Try different port
uvicorn backend.main:app --port 8001
```

### Frontend won't load
```bash
# Clear node_modules
rm -r frontend/node_modules

# Clear npm cache
npm cache clean --force

# Reinstall
npm install
```

### Docker issues
```bash
# Clean everything
docker-compose down -v

# Rebuild images
docker-compose build --no-cache

# Start fresh
docker-compose up
```

---

## Performance Tuning

### For High Traffic
```python
# Increase worker processes
uvicorn backend.main:app --workers 4 --loop uvloop

# Enable caching
REDIS_URL=redis://localhost:6379

# Batch processing
batch_size = 32
```

### For GPU Optimization
```python
# Use half precision
half = True  # In YOLO training

# Batch inference
models.predict_batch(images, batch_size=32)
```

---

## Status Checks

```bash
# Backend health
curl http://localhost:8000/ -s | jq .

# Frontend health
curl http://localhost:3000/ -s | head -20

# Database health
psql -h localhost -U traffic_user -c "SELECT 1;"

# Docker health
docker ps --format "table {{.Names}}\t{{.Status}}"
```

---

## Deployment Progress

```
✅ Backend API - Ready
✅ Frontend Dashboard - Ready
✅ Docker Setup - Ready  
✅ AWS Infrastructure - Ready
✅ YOLO Training - Ready
✅ LSTM Prediction - Ready
✅ RAG System - Ready
✅ Database - Ready
✅ Documentation - Ready
✅ CI/CD Pipeline - Ready
```

**System Status: 🟢 PRODUCTION READY**

---

## Need Help?

- Backend issues → Check `backend/main.py`
- Frontend issues → Check browser console (F12)
- Docker issues → Check logs: `docker-compose logs`
- AWS issues → Check CloudFormation events
- Training issues → Check GPU availability
- General issues → Check README.md

**Documentation:** See `README.md` in each folder

**Next Steps:** Deploy to AWS or run locally with Docker Compose
