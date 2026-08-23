# Assignment 9 - Container Management and Networking

Use the Assignment 8 image to demonstrate the lifecycle:

```sh
docker run --name raghav-network-a9 -d -p 5001:5000 raghav-flask-app:assignment-8
docker ps
docker inspect raghav-network-a9
docker stop raghav-network-a9
docker ps -a
docker rm raghav-network-a9
```
