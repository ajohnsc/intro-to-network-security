#!/bin/bash

docker compose up -d &&
docker exec -ti attacker /bin/bash
