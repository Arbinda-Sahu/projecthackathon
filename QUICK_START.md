# Quick Start Guide - Intelligent Access Management System

## Prerequisites

- Docker and Docker Compose installed
- At least 8GB RAM available
- Python 3.9+ (for local development)

## Quick Setup

### 1. Clone and Setup
```bash
# Clone the repository
git clone <repository-url>
cd intelligent-access-system

# Copy environment file
cp env.example .env

# Edit environment variables (optional)
nano .env
```

### 2. Start the System
```bash
# Start all services with Docker Compose
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f app
```

### 3. Access the System

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Grafana Dashboard**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

### 4. Initial Setup

#### Create Admin User
```bash
# Login with default credentials
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

#### Add Test Camera
```bash
# Get access token from login response
TOKEN="your-access-token"

# Add a test camera
curl -X POST "http://localhost:8000/api/v1/admin/cameras" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "camera_id": "test-camera-1",
    "location": "Main Entrance",
    "ip_address": "192.168.1.100",
    "fps": 30,
    "resolution": "640x480",
    "model": "IP Camera"
  }'
```

#### Register Test Employee
```bash
# Register an employee
curl -X POST "http://localhost:8000/api/v1/access/employee" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john.doe@company.com",
    "department": "Engineering",
    "access_level": "standard",
    "access_card_id": "CARD001"
  }'
```

## Development Setup

### 1. Local Development
```bash
# Install Python dependencies
pip install -r requirements.txt

# Set up environment
cp env.example .env
# Edit .env with your settings

# Start Elasticsearch and Redis
docker-compose up -d elasticsearch redis

# Run the application
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Testing
```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=app tests/
```

## API Usage Examples

### Authentication
```python
import requests

# Login
response = requests.post("http://localhost:8000/api/v1/auth/login", 
    data={"username": "admin", "password": "admin123"})
token = response.json()["access_token"]

# Use token for authenticated requests
headers = {"Authorization": f"Bearer {token}"}
```

### Process Access Request
```python
# Process access request with image
with open("test_image.jpg", "rb") as f:
    files = {"image": f}
    data = {
        "camera_id": "test-camera-1",
        "location": "Main Entrance",
        "employee_id": "optional-employee-id"
    }
    
    response = requests.post(
        "http://localhost:8000/api/v1/access/request",
        headers=headers,
        data=data,
        files=files
    )
    
    result = response.json()
    print(f"Access granted: {result['access_granted']}")
    print(f"Employee ID: {result['employee_id']}")
    print(f"Confidence: {result['confidence_score']}")
```

### Get System Health
```python
# Check system health
response = requests.get("http://localhost:8000/api/v1/admin/system/health", 
    headers=headers)
health = response.json()

print(f"System Status: {health['status']}")
print(f"Active Cameras: {health['cameras_active']}")
print(f"Active Incidents: {health['active_incidents']}")
```

## Monitoring

### Prometheus Metrics
- **Access Requests**: `access_requests_total`
- **Face Detections**: `face_detections_total`
- **Tailgating Detections**: `tailgating_detections_total`
- **System Resources**: `system_memory_usage_bytes`, `system_cpu_usage_percent`

### Grafana Dashboards
1. **System Overview**: CPU, memory, disk usage
2. **Access Control**: Success rates, response times
3. **Security**: Incident counts, detection rates
4. **Camera Health**: Camera status and performance

## Troubleshooting

### Common Issues

#### 1. Elasticsearch Connection Failed
```bash
# Check Elasticsearch status
docker-compose logs elasticsearch

# Restart Elasticsearch
docker-compose restart elasticsearch
```

#### 2. YOLO Model Not Found
```bash
# Download YOLO model manually
wget -O models/yolo_weights/yolov8n.pt \
  https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
```

#### 3. Camera Connection Issues
```bash
# Check camera configuration
curl -X GET "http://localhost:8000/api/v1/admin/cameras" \
  -H "Authorization: Bearer $TOKEN"

# Update camera settings
curl -X PUT "http://localhost:8000/api/v1/admin/cameras/test-camera-1" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "maintenance"}'
```

#### 4. High Memory Usage
```bash
# Check system resources
docker stats

# Restart services
docker-compose restart

# Increase Elasticsearch memory
# Edit docker-compose.yml and update ES_JAVA_OPTS
```

### Logs and Debugging
```bash
# View application logs
docker-compose logs -f app

# View specific service logs
docker-compose logs elasticsearch
docker-compose logs redis

# Check system health
curl http://localhost:8000/health
```

## Production Deployment

### 1. Environment Configuration
```bash
# Set production environment variables
export DEBUG=false
export LOG_LEVEL=WARNING
export SECRET_KEY=your-production-secret-key
```

### 2. Security Setup
```bash
# Enable Elasticsearch security
# Update docker-compose.yml with security settings

# Set up SSL certificates
# Configure nginx with SSL

# Set up firewall rules
```

### 3. Monitoring Setup
```bash
# Configure alerting rules
# Set up email/SMS notifications
# Configure backup strategies
```

## Performance Tuning

### 1. Elasticsearch Optimization
```yaml
# In docker-compose.yml
environment:
  - "ES_JAVA_OPTS=-Xms2g -Xmx2g"
  - "indices.memory.index_buffer_size=30%"
```

### 2. Application Optimization
```python
# In app/config.py
# Adjust these settings for your environment
CAMERA_FPS = 15  # Lower for better performance
CONFIDENCE_THRESHOLD = 0.7  # Higher for accuracy
MAX_CAMERAS = 20  # Based on your hardware
```

### 3. Database Optimization
```bash
# Optimize Elasticsearch indices
curl -X PUT "localhost:9200/employees/_settings" \
  -H "Content-Type: application/json" \
  -d '{"index": {"number_of_replicas": 1}}'
```

## Support and Documentation

- **API Documentation**: http://localhost:8000/docs
- **System Health**: http://localhost:8000/health
- **Monitoring**: http://localhost:3000 (Grafana)
- **Metrics**: http://localhost:9090 (Prometheus)

For additional support, check the logs and system health endpoints for detailed error information. 