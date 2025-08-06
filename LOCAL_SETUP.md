# 🏠 Local Setup Guide - Intelligent Access Management System

This guide will help you run the Intelligent Access Management System locally without Docker.

## 📋 Prerequisites

- **Python 3.8+** (3.13 recommended)
- **pip** (Python package installer)
- **Git** (for cloning the repository)

## 🚀 Quick Start

### Option 1: Automatic Setup (Windows)
```bash
# Double-click the batch file
run_local.bat
```

### Option 2: Automatic Setup (Python)
```bash
# Run the Python setup script
python run_local.py
```

### Option 3: Manual Setup
Follow the steps below for manual installation.

## 📦 Manual Installation

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd intelligent-access-system
```

### Step 2: Create Environment File
```bash
# Windows
copy env.example .env

# Linux/Mac
cp env.example .env
```

### Step 3: Install Dependencies
```bash
# Install simplified requirements (recommended)
pip install -r requirements_simple.txt

# Or install full requirements (may have compatibility issues)
pip install -r requirements.txt
```

### Step 4: Start External Services (Optional)

#### Elasticsearch
```bash
# Using Docker
docker run -d --name elasticsearch -p 9200:9200 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  docker.elastic.co/elasticsearch/elasticsearch:8.11.0

# Or download from https://elastic.co
```

#### Redis
```bash
# Using Docker
docker run -d --name redis -p 6379:6379 redis:7-alpine

# Or install locally from https://redis.io
```

### Step 5: Run the Application
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## 🌐 Access the Application

Once running, you can access:

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Root Endpoint**: http://localhost:8000/
- **Alternative Docs**: http://localhost:8000/redoc

## 🔧 Configuration

### Environment Variables
Edit the `.env` file to customize settings:

```env
# Application Settings
DEBUG=false
LOG_LEVEL=INFO
HOST=0.0.0.0
PORT=8000

# Security
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
ELASTICSEARCH_URL=http://localhost:9200
REDIS_URL=redis://localhost:6379

# AI/ML Models
YOLO_MODEL_PATH=models/yolo_weights/yolov8n.pt
CONFIDENCE_THRESHOLD=0.5
FACE_RECOGNITION_TOLERANCE=0.6
```

## 🧪 Testing the API

### 1. Health Check
```bash
curl http://localhost:8000/health
```

### 2. Authentication
```bash
# Login (using default credentials)
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 3. Access Control
```bash
# Process access request
curl -X POST "http://localhost:8000/api/v1/access/request" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"camera_id": "cam001", "location": "main_entrance"}'
```

## 📁 Project Structure

```
intelligent-access-system/
├── app/                    # Main application code
│   ├── main.py            # FastAPI application entry point
│   ├── config.py          # Configuration settings
│   ├── database/          # Database models and client
│   ├── services/          # AI/ML services
│   ├── api/               # API routes and middleware
│   └── utils/             # Utility functions
├── models/                # AI model files
├── monitoring/            # Monitoring configuration
├── nginx/                 # Nginx configuration
├── requirements_simple.txt # Simplified dependencies
├── run_local.py          # Python setup script
├── run_local.bat         # Windows setup script
└── .env                  # Environment variables
```

## 🔍 Troubleshooting

### Common Issues

#### 1. Python Version Issues
```bash
# Check Python version
python --version

# Should be 3.8+ for best compatibility
```

#### 2. Missing Dependencies
```bash
# Reinstall requirements
pip install --upgrade -r requirements_simple.txt
```

#### 3. Port Already in Use
```bash
# Change port in .env file
PORT=8001

# Or kill the process using the port
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

#### 4. Elasticsearch Connection Issues
```bash
# Check if Elasticsearch is running
curl http://localhost:9200

# Start Elasticsearch if needed
docker run -d --name elasticsearch -p 9200:9200 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  docker.elastic.co/elasticsearch/elasticsearch:8.11.0
```

#### 5. Redis Connection Issues
```bash
# Check if Redis is running
redis-cli ping

# Start Redis if needed
docker run -d --name redis -p 6379:6379 redis:7-alpine
```

### Debug Mode
Enable debug mode for more detailed logs:

```env
DEBUG=true
LOG_LEVEL=DEBUG
```

## 🚀 Development

### Running in Development Mode
```bash
# Enable auto-reload
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload --log-level debug
```

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests
pytest tests/
```

### Code Formatting
```bash
# Install development tools
pip install black isort flake8

# Format code
black app/
isort app/
flake8 app/
```

## 📊 Monitoring

### Health Endpoints
- **System Health**: http://localhost:8000/health
- **API Health**: http://localhost:8000/api/v1/admin/system/health

### Metrics
- **Prometheus Metrics**: http://localhost:8001/metrics (if monitoring is enabled)

## 🔐 Security

### Default Credentials
- **Username**: admin
- **Password**: admin123

⚠️ **Important**: Change these credentials in production!

### JWT Tokens
The system uses JWT tokens for authentication. Tokens expire after 30 minutes by default.

## 📈 Performance

### Recommended System Requirements
- **CPU**: 4+ cores
- **RAM**: 8GB+
- **Storage**: 10GB+ free space
- **GPU**: Optional (for AI processing)

### Optimization Tips
1. Use SSD storage for better database performance
2. Increase JVM heap size for Elasticsearch
3. Use GPU acceleration for AI models (if available)

## 🤝 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review the logs in the console output
3. Check the API documentation at http://localhost:8000/docs
4. Verify all external services are running

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details. 