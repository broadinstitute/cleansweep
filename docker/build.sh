#!/bin/bash

set -e

VERSION=1.0.0
IMAGE=us-central1-docker.pkg.dev/gcid-bacterial/gcid-bacterial/cleansweep

echo Building the Docker image...
docker build -f docker/Dockerfile . -t $IMAGE:$VERSION

echo Pushing to Artifact Registry...
# Requires a one-time: gcloud auth configure-docker us-central1-docker.pkg.dev
docker push $IMAGE:$VERSION

echo Done!
