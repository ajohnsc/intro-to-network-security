#!/bin/bash

check_docker(){
	docker --version
}

pull_image(){
	docker compose pull metasploitable
}

build_image(){
	docker compose build attacker
	docker compose build instruction
}

check_docker && \
build_image && \
pull_image
