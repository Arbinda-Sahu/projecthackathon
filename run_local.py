#!/usr/bin/env python3
"""
Local Development Server for Intelligent Access Management System
"""
import os
import sys
import subprocess
import time
import requests
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_requirements():
    """Install project requirements"""
    print("📦 Installing requirements...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements_simple.txt"], 
                      check=True, capture_output=True)
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not Path(".env").exists():
        print("📝 Creating .env file...")
        try:
            subprocess.run(["copy", "env.example", ".env"], shell=True, check=True)
            print("✅ .env file created")
        except subprocess.CalledProcessError:
            print("⚠️  Could not create .env file automatically")
            print("   Please copy env.example to .env manually")
    else:
        print("✅ .env file already exists")

def check_dependencies():
    """Check if required dependencies are available"""
    print("🔍 Checking dependencies...")
    try:
        import fastapi
        import uvicorn
        import pydantic
        import elasticsearch
        import cv2
        import numpy
        print("✅ All core dependencies available")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def start_elasticsearch():
    """Start Elasticsearch if not running"""
    print("🔍 Checking Elasticsearch...")
    try:
        response = requests.get("http://localhost:9200", timeout=5)
        if response.status_code == 200:
            print("✅ Elasticsearch is running")
            return True
    except requests.exceptions.RequestException:
        print("⚠️  Elasticsearch not running")
        print("   You can start it with: docker run -d --name elasticsearch -p 9200:9200 -e 'discovery.type=single-node' -e 'xpack.security.enabled=false' docker.elastic.co/elasticsearch/elasticsearch:8.11.0")
        return False

def start_redis():
    """Start Redis if not running"""
    print("🔍 Checking Redis...")
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        r.ping()
        print("✅ Redis is running")
        return True
    except Exception:
        print("⚠️  Redis not running")
        print("   You can start it with: docker run -d --name redis -p 6379:6379 redis:7-alpine")
        return False

def run_application():
    """Run the FastAPI application"""
    print("🚀 Starting Intelligent Access Management System...")
    print("📖 API Documentation will be available at: http://localhost:8000/docs")
    print("🏥 Health check will be available at: http://localhost:8000/health")
    print("🔗 Root endpoint: http://localhost:8000/")
    print("\n" + "="*60)
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "app.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Failed to start application: {e}")

def main():
    """Main function"""
    print("🤖 Intelligent Access Management System - Local Setup")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Create .env file
    create_env_file()
    
    # Install requirements
    if not install_requirements():
        print("❌ Failed to install requirements. Please check the error above.")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Missing dependencies. Please install them manually.")
        return
    
    # Check external services
    print("\n🔍 Checking external services...")
    elasticsearch_ok = start_elasticsearch()
    redis_ok = start_redis()
    
    if not elasticsearch_ok or not redis_ok:
        print("\n⚠️  Some external services are not running.")
        print("   The application may not work correctly without them.")
        print("   You can start them using Docker commands shown above.")
        response = input("\n🤔 Continue anyway? (y/N): ")
        if response.lower() != 'y':
            return
    
    # Run the application
    run_application()

if __name__ == "__main__":
    main() 