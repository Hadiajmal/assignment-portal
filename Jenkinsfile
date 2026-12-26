pipeline {
    agent any

    triggers { githubPush() }

    options { disableConcurrentBuilds() }

    stages {
        stage('Docker Info') {
            steps {
                sh 'docker version'
                sh 'docker compose version'
            }
        }

        stage('Build') {
            steps {
                script {
                    env.IMAGE_TAG = env.GIT_COMMIT
                    env.IMAGE = "assignment-portal:${env.GIT_COMMIT}"
                }
                sh 'docker build -t "$IMAGE" .'
            }
        }

        stage('Test with Docker') {
            steps {
                sh '''
                    rm -rf reports && mkdir reports
                    status=0
                    docker run --name "test-docker-$BUILD_NUMBER" "$IMAGE" \
                        python -m pytest -v -p no:cacheprovider --junitxml=/tmp/results.xml || status=$?
                    docker cp "test-docker-$BUILD_NUMBER:/tmp/results.xml" reports/docker.xml || true
                    exit $status
                '''
            }
        }

        stage('Test with Compose') {
            steps {
                sh '''
                    status=0
                    docker compose run --name "test-compose-$BUILD_NUMBER" test \
                        python -m pytest -v -p no:cacheprovider --junitxml=/tmp/results.xml || status=$?
                    docker cp "test-compose-$BUILD_NUMBER:/tmp/results.xml" reports/compose.xml || true
                    exit $status
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker compose up -d --no-build portal'
                sh 'docker tag "$IMAGE" assignment-portal:latest'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub',
                        usernameVariable: 'DH_USER', passwordVariable: 'DH_TOKEN')]) {
                    sh '''
                        echo "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin
                        docker tag "$IMAGE" "$DH_USER/assignment-portal:$GIT_COMMIT"
                        docker push "$DH_USER/assignment-portal:$GIT_COMMIT"
                        docker logout
                    '''
                }
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    id=$(docker compose ps -q portal)
                    for i in $(seq 1 30); do
                        state=$(docker inspect -f '{{.State.Health.Status}}' "$id")
                        echo "attempt $i: $state"
                        if [ "$state" = "healthy" ]; then
                            curl -fsS http://host.docker.internal:5000/health
                            exit 0
                        fi
                        sleep 2
                    done
                    docker compose logs portal
                    exit 1
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f "test-docker-$BUILD_NUMBER" "test-compose-$BUILD_NUMBER" >/dev/null 2>&1 || true'
            junit testResults: 'reports/*.xml', allowEmptyResults: true
        }
    }
}
