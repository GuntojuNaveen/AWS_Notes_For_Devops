#!/bin/bash
set -e

# List running containers and stop them by ID
cont1 = `docker ps | awk -F " " '{print $1}'`
docker rm -f $cont1
