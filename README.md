# Flask Docker Demo Service

A lightweight Python Flask web application packaged with Docker and managed with Git and GitHub.

## Features

- **`GET /`** — HTML dashboard displaying service status, container hostname, UTC timestamp, and workflow tasks.
- **`GET /health`** — JSON health-check endpoint returning HTTP `200` and service metadata.
- **`GET /api/tasks`** — JSON endpoint returning the sample workflow task list.
- **`GET /api/info`** — JSON endpoint returning application name, version, author, and available endpoints.

## Project Structure

```text
flask-docker-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── templates/
    └── index.html
```

## Prerequisites

- Python 3.10+ (tested with Python 3.12 and 3.14)
- Git (`git --version`)
- GitHub account
- Docker Desktop (`docker --version`)

## Git & GitHub Workflow Commands

```bash
# 1. Initialize repository and configure Git identity
git init -b main
git config user.name "suryakant Singh"
git config user.email "surya@gmail.com"

# 2. Inspect working tree, stage files, and commit
git status
git add app.py requirements.txt .gitignore templates/
git commit -m "feat: add initial Flask web application"
git log --oneline

# 3. Connect to GitHub remote and push main
git remote add origin https://github.com/Aromaticc/flask-docker-appp.git
git remote -v
git push -u origin main

# 4. Feature branch workflow & Pull Request
git checkout -b feature/add-info-endpoint
# (make code change, then stage & commit)
git add app.py
git commit -m "feat: add /api/info endpoint"
git push -u origin feature/add-info-endpoint
# Open a Pull Request on GitHub and merge into main, then sync locally:
git checkout main
git pull origin main
git log --oneline --graph --all
```

## Docker Build, Run & Lifecycle Commands

```bash
# Build Docker image with meaningful name and tag
docker build -t flask-docker-app:v1.0 .
docker images

# Run container in detached mode mapping host port 5000 -> container port 5000
docker run -d --name flask-app-container -p 5000:5000 flask-docker-app:v1.0

# View running containers and logs
docker ps
docker logs flask-app-container

# Stop, restart, and remove container when finished
docker stop flask-app-container
docker restart flask-app-container
docker stop flask-app-container
docker rm flask-app-container
```

## How to Test the Application

### Option 1: Using Docker (Recommended)

1. Start the container with `docker run -d --name flask-app-container -p 5000:5000 flask-docker-app:v1.0`.
2. Open `http://localhost:5000` in your browser, or run:

```bash
curl http://localhost:5000/health
curl http://localhost:5000/api/tasks
curl http://localhost:5000/api/info
```

### Option 2: Running Locally with Python

```bash
pip install -r requirements.txt
python app.py
```

Then visit `http://localhost:5000` or `http://localhost:5000/health`.
