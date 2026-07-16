#!/bin/bash
set -e
docker pull nav8978/simple-python-flask-app
docker run -d -p 5000:5000 nav8978/simple-python-flask-app
