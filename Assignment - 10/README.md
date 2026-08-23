# Assignment 10 - Docker Volumes

```sh
docker build -t raghav-flask-app:assignment-10 my-flask-app
docker volume create raghav-app-data
docker run --name raghav-volume-a10 -d -p 5002:5000 -v raghav-app-data:/app/data raghav-flask-app:assignment-10
```

Refresh `http://localhost:5002`, remove the container, then run a new container
with the same named volume to verify the greeting log persists.
