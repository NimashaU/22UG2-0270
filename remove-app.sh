#!/bin/bash
echo "Removing app..."
docker-compose down -v --rmi all
docker network rm guestbook-net || true
docker volume rm db_data || true

