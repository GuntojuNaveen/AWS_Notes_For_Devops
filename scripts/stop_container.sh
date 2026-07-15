#!/bin/bash
set -e

# List running containers and stop them by ID
docker ps -q | xargs -r docker stop
