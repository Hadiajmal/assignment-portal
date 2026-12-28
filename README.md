# Assignment Submission Portal

Flask app for submitting assignments. Submissions are saved in `$DATA_DIR/submissions.json`.

| Variable | Meaning | Default in image |
|---|---|---|
| PORT | port the app listens on | 5000 |
| DATA_DIR | folder for saved data | /data |

## Method 1: Dockerfile
```
docker build -t assignment-portal:latest .
docker run -d --name portal-run -p 5000:5000 -v portal-data:/data assignment-portal:latest
docker run --rm assignment-portal:latest python -m pytest -v -p no:cacheprovider
docker rm -f portal-run
```

## Method 2: Docker Compose
```
docker compose up -d --build
docker compose run --rm test
docker compose down      # containers removed, data kept
docker compose down -v   # ALSO deletes the portal-data volume (all submissions)
```

## Jenkins
```
docker build -t jenkins-docker jenkins
docker run -d --name jenkins-final -u root -p 8080:8080 -v jenkins_final_home:/var/jenkins_home -v /var/run/docker.sock:/var/run/docker.sock jenkins-docker
```
Create a Pipeline job (Pipeline script from SCM, `Jenkinsfile`), enable
"GitHub hook trigger for GITScm polling", and add a GitHub webhook to
`<tunnel-url>/github-webhook/`. Docker Hub login uses the Jenkins credential with ID `dockerhub`.
Demo: passing build 
 
Docker Hub: https://hub.docker.com/r/hadiajmal/assignment-portal 
Screenshots: [lab-final-evidence.pdf](screenshots/lab-final-evidence.pdf) 
Viva demo 
