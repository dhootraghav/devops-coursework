# Assignment 8 - Dockerfile and Image Build

Build and run:

```sh
docker build -t raghav-flask-app:assignment-8 my-flask-app
docker run --name raghav-flask-a8 -d -p 5001:5000 raghav-flask-app:assignment-8
curl http://localhost:5001
```
