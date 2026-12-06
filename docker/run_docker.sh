#! /bin/bash

# Run container with name DOCKER_NAME, open a terminal, mount the folder algorithm, give name gpsm_container to the container
DOCKER_NAME="gsi_image"


docker rm -f gsi_image_container

docker run --name gsi_image_container --rm -v /home/frosa/graph-matching-analysis:/graph-matching-analysis -v /mnt/extra24g/frosa/dataset:/dataset --gpus all -p 1236:1236 -it --detach-keys=ctrl-d $DOCKER_NAME /bin/bash

# docker container exec -it --detach-keys=ctrl-d gsi_image_container /bin/bash
