# Flask Application with Docker and Jenkins CI/CD

## Overview
Flask web application containerized with Docker and CI/CD pipeline using Jenkins.

## What's Inside
- **app.py** - Flask web application
- **Dockerfile** - Docker container configuration  
- **requirements.txt** - Python dependencies
- **Jenkinsfile** - CI/CD pipeline stages

## Technologies
Python, Flask, Docker, Jenkins, GitHub

## How to Run
1. Build image: `docker build -t flask-app:1.0 .`
2. Run container: `docker run -d -p 5000:5000 flask-app:1.0`
3. Visit: http://localhost:5000

## API Endpoints
- `GET /` - Hello DevOps message
- `GET /health` - Health check

## Pipeline Stages
1. Checkout - Pull from GitHub
2. Build - Build Docker image
3. Test - Run tests
4. Push - Push to Docker Hub
5. Deploy - Deploy on EC2

## Author
Pallavi Nagaraj
GitHub: https://github.com/palzn
