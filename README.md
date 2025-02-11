# Milo-BackEnd
Using bind-mounts instead of volumes

Run this docker-compose.yml to generate the containers:

version: "3"
services:
  milo-db:
    image: danie1999/image_milo_db:latest
    container_name: container_milo_db
    restart: always
    stdin_open: true
    tty: true
    ports:
      - 5432:5432
    volumes:
    - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "postgres"]
      interval: 5s
      retries: 5
      timeout: 5s

  milo-backend:
    image: danie1999/image_backend:latest
    container_name: milo_backend
    depends_on:
      milo-db:
        condition: service_healthy
    ports:
      - 8000:8000
    volumes: 
      - .:/milo-backend-docker
volumes:
    pgdata:

