# Intelligent Office Access Management System

## Overview
An AI-powered office access management system that uses computer vision and machine learning to provide secure, intelligent access control. The system leverages YOLO (You Only Look Once) for real-time object detection and face recognition to identify employees and detect potential security threats like tailgating.

## Key Features
- **Employee Identification**: Real-time face detection and body dimension analysis
- **Access Control**: Secure card-based and biometric access
- **Tailgating Detection**: AI-powered detection of unauthorized access attempts
- **Multi-Camera Support**: Distributed camera network with automatic failover
- **Elastic Database**: Scalable data storage with automatic scaling
- **Security Monitoring**: Real-time security alerts and incident reporting

## Technology Stack
- **Backend**: Python 3.9+
- **AI/ML**: YOLO v8, OpenCV, TensorFlow
- **Database**: Elasticsearch (for scalable data storage)
- **API**: FastAPI (RESTful API)
- **Authentication**: JWT tokens
- **Real-time**: WebSocket connections
- **Monitoring**: Prometheus + Grafana

## Project Structure
```
intelligent_access_system/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py              # Configuration settings
│   ├── database/
│   │   ├── __init__.py
│   │   ├── elastic_client.py   # Elasticsearch connection
│   │   └── models.py          # Data models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── yolo_detector.py   # YOLO object detection
│   │   ├── face_recognition.py # Face recognition service
│   │   ├── access_control.py  # Access control logic
│   │   └── camera_manager.py  # Camera management
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py        # Authentication endpoints
│   │   │   ├── access.py      # Access control endpoints
│   │   │   └── admin.py       # Admin endpoints
│   │   └── middleware/
│   │       ├── __init__.py
│   │       └── auth.py        # JWT authentication middleware
│   └── utils/
│       ├── __init__.py
│       ├── security.py        # Security utilities
│       └── monitoring.py      # System monitoring
├── models/
│   └── yolo_weights/         # Pre-trained YOLO models
├── tests/
│   └── __init__.py
├── requirements.txt
├── docker-compose.yml
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.9+
- Docker & Docker Compose
- Elasticsearch 8.x
- OpenCV dependencies

### Quick Start
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables
4. Run with Docker: `docker-compose up -d`

## API Documentation
- **Base URL**: `http://localhost:8000`
- **API Docs**: `http://localhost:8000/docs`
- **Admin Panel**: `http://localhost:8000/admin`

## Security Features
- JWT-based authentication
- Encrypted data storage
- Real-time threat detection
- Audit logging
- GDPR compliance

## Monitoring & Alerts
- Real-time system health monitoring
- Automatic camera failure detection
- Security incident alerts
- Performance metrics dashboard 