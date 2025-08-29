# Guestbook App

## Deployment Requirements
- Docker
- Docker Compose

## Application Description
This is a simple Guestbook web app where users can submit their name and a message. The messages are stored in a MySQL database and displayed on the frontend.

## Network and Volume Details
- Network: `guestbook-net` (connects all services)
- Volume: `db_data` (persists database data)

## Container Configuration
1. **Database (db):** MySQL with persistent storage.
2. **Backend (backend):** Flask app providing REST API for storing/retrieving messages.
3. **Frontend (frontend):** Nginx server serving static HTML + proxying requests to backend.

## Container List
- `db` → MySQL database
- `backend` → Flask API
- `frontend` → Nginx with UI

## Instructions
```bash
# Prepare application
./prepare-app.sh

# Start application
./start-app.sh
# App runs at http://localhost:8080

# Stop application
./stop-app.sh

# Remove everything
./remove-app.sh

# The Guestbook App is a small web application where users can add their name and a message. These messages are stored in a MySQL database, managed through a Flask backend, and displayed on a clean web interface powered by Nginx. It’s a simple example of a full-stack app using Docker containers.