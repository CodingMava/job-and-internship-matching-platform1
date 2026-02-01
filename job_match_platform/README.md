# Scalable Job & Internship Matching Platform

A full-stack platform for matching students to companies/jobs with real-time application updates.

## Tech Stack
- **Backend**: Django (Python)
- **Real-time**: Node.js + Socket.IO
- **Database**: PostgreSQL (Dockerized)
- **Caching/PubSub**: Redis (Dockerized)

## Architecture
1. **Django Backend**: Handles Users, Job Postings, and Applications.
   - Calculates matching scores (Jaccard similarity of skills).
   - Publishes application status changes to Redis.
2. **Node.js Service**: Subscribes to Redis channels and pushes updates to connected clients via WebSockets.

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Or: Python 3.9+, Node.js 18+, Redis installed locally.

### Running with Docker (Recommended)
```bash
docker-compose up --build
```
This will start:
- Backend at `http://localhost:8000`
- Real-time Service at `http://localhost:3000`
- Postgres & Redis

### Manual Setup (Without Docker)

1. **Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```

2. **Real-time Service**
   ```bash
   cd realtime-service
   npm install
   npm start
   ```

## Features Implemented
- **Accounts**: Custom User model with Student and Company profiles.
- **Jobs**: Job posting with Skill-based matching logic (`get_matching_score`).
- **Applications**: Status tracking (Applied -> Interview -> Offer).
- **Notifications**: Updates trigger Redis messages -> Socket.IO -> Client.
