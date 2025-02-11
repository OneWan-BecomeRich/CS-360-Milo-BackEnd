# Milo-BackEnd
Using bind-mounts instead of volumes.
docker-compose.yml file for sharing

Run this docker-compose.yml to generate the containers:

With volumes:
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

With bind mounts:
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
    - ./pgdata:/var/lib/postgresql/data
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

tag the images:
docker tag image_milo_db danie1999/image_milo_db:latest
docker tag image_backend danie1999/image_backend:latest

push the images:
docker push danie1999/image_backend:latest
docker push danie1999/image_backend:latest

this is for my mates:

first do this:
docker pull danie1999/image_backend
docker pull danie1999/image_milo_db

then run:
docker-compose -f docker-compose-sharing.yml up -d

if necessary run:
docker restart milo_backend 