# Welcome to Introduction of Network Security
#### Author: Engr. Aaron John Canlas
##### September 8,2025
This is a workshop that is designed to teach basics of Network Security and a Hands-on workshop using Metasploitable and Metaploit-Framework to Rizal Technological Unversity students.

# Prerequisites

For Windows machine you need the following:
1. [Git Bash](https://github.com/git-for-windows/git/releases/download/v2.51.0.windows.1/Git-2.51.0-64-bit.exe)
2. [Docker Desktop](https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe?utm_source=docker&utm_medium=webreferral&utm_campaign=docs-driven-download-win-amd64)

For Mac machnes you need the following:
1. [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/)

# Setup

This is a workshop is built on `docker` for minimal setup, for uniformity this uses `docker compose` command based on this repository to create the same environment for everybody

*Note: The IP addresses may vary on this installation but will render the right IP here*

There are 3 Containers for this workshop
|Name|Description|
|--|--|
|Attacker|This is an Ubuntu 24.04 machine with Metasploit-framework installed|
|Metasploitable|This is a purposefully vulnerable container for us to test Metasploit framework|
|Instruction|This is the container where this instruction lives|

# Preparation

After installing all that is needed go to your Bash/Git-Bash and do the folliowing:

1. Clone the repository

``
$ git clone https://github.com/ajohnsc/intro-to-network-security.git
``

2. Upon Cloning you can move inside the directory

``
$ cd intro-to-network-security
``

3. Run the prepare script (you need to do this once)

``
$ bash prepare.sh
``

*NOTE: this script needs stable internet access, and takes roughly 30 mins - 1 hour*

4. If all goes well it will look like this if you use `docker images`

``$ docker images``

``REPOSITORY TAG IMAGE ID CREATED  SIZE``

``metasploitable-instruction latest  f1e87371393f 10 hours ago 131MB``

``metasploitable-attacker  latest  b7c6cdc5eefb 11 hours ago 1.04GB``

``tleemcjr/metasploitable2 latest  db90cb788ea1 7 years ago  1.51GB``

*Note: It should have 3 images if you have a clean install of Docker*

5. the you are ready for the workshop !

# Start the Workshop

To start the workshop run the `start.sh`  script.

`` $ bash start.sh``

You will see you that you are inside the attacker container if you see this as your prompt:

``root@attacker:~#``

Now you can open your browser to: http://localhost:8080 to follow along with the instruction.

# Stop the Workshop

If you are in the attacker prompt you need to `exit` first

``root@attacker:~# exit``

``$ <- this means you are outside``

Then you can stop the workshop using the `stop.sh` script.

``$ bash stop.sh``
