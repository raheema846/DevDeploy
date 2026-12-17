# DevDeploy – Automated Multi-Stage Docker & CI/CD Pipeline Hub

## Overview

DevDeploy is a DevOps project developed as part of the SkillMe DevOps and CI/CD Internship. The project focuses on containerization, version control, automated testing and CI/CD pipeline implementation.

## Week 1 – Git Basics and Docker Containerization

A lightweight Flask-based Notes API packaged inside a Docker container to ensure consistent application execution across different environments.

## Features

- REST API using Python Flask
- In-memory notes storage
- Application health monitoring endpoint
- Docker containerization
- Lightweight Python base image
- Git version control
- Reproducible application environment

## Technologies Used

- Python 3.12
- Flask
- Docker
- Git and GitHub
- Visual Studio Code

## Project Structure

    DevDeploy/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── .dockerignore
    ├── .gitignore
    └── README.md

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application welcome message |
| GET | /notes | Retrieve sample notes |
| GET | /health | Check application health |

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

## Run Using Docker

Build the Docker image:

    docker build -t devdeploy .

Run the container:

    docker run -d --name devdeploy-container -p 127.0.0.1:8000:8000 devdeploy

Verify the running container:

    docker ps

View container logs:

    docker logs devdeploy-container

Stop the container:

    docker stop devdeploy-container

## Application URLs

- Home: http://localhost:8000/
- Notes: http://localhost:8000/notes
- Health: http://localhost:8000/health

## Learning Outcomes

- Git repository initialization and version control
- REST API development using Flask
- Docker image creation and container management
- Dependency management
- Application testing and documentation

## Future Enhancements

- Database integration
- Multi-stage Docker builds
- Automated testing
- CI/CD pipeline integration

## Developer

Raheema C

B.Tech Computer Science and Engineering (Cyber Security)

SkillMe DevOps and CI/CD Internship
