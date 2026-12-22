# Docker Introduction – Hero Vired Batch 17B

## Project Overview

This project demonstrates containerization of a Python Flask application using Docker.

## Technologies Used

- Python 3.11
- Flask
- Docker Desktop
- Docker Hub
- Git and GitHub

## Application Features

- Home route: `/`
- Contact route: `/contact`

## Dockerfile

The Dockerfile uses Python Alpine as the base image, installs dependencies, copies the application files, and starts the Flask application.

```dockerfile
FROM python:3.11-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## Practical Tasks Completed

1. Created a Flask application.
2. Created a Dockerfile.
3. Built Docker image `flask-demo:v1`.
4. Ran the container using Docker.
5. Tested the application using port mapping.
6. Ran the same image simultaneously on ports 5001, 8080, and 9090.
7. Checked containers using `docker ps`.
8. Inspected containers using `docker inspect`.
9. Viewed application logs using `docker logs`.
10. Logged in to Docker Hub.
11. Tagged the image as `skldoc/flask-app:v3`.
12. Pushed the image to Docker Hub.
13. Removed the local image tag.
14. Pulled the image again from Docker Hub.
15. Verified the pulled image.

## Docker Hub Repository

[https://hub.docker.com/r/skldoc/flask-app](https://hub.docker.com/r/skldoc/flask-app)

## Run the Application

```bash
docker pull skldoc/flask-app:v3
docker run -d -p 5001:5000 --name flask-hub-test skldoc/flask-app:v3
```

Open in browser:

- http://localhost:5001
- http://localhost:5001/contact

## Learning Outcome

Learned Docker images, containers, port mapping, container lifecycle, Docker Hub tagging, pushing and pulling images.

## Course

Hero Vired – Postgraduate Program in Multi Cloud Architecture & DevOps

Batch: 17B

## Screenshots

### 1. Dockerfile

![Dockerfile](screenshots/01-dockerfile.png)

### 2. Three Containers on Different Ports

![Three Containers](screenshots/02-three-containers.png)

### 3. Browser Test

![Browser Test](screenshots/03-browser-test.png)

### 4. Docker Hub Repository

![Docker Hub](screenshots/04-dockerhub-v3.png)

### 5. Docker Push and Pull

![Docker Push and Pull](screenshots/05-docker-push-pull.png)
