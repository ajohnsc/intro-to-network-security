FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install net-tools -y && \
    apt-get install nmap curl gpg -y

WORKDIR /root

COPY msfscript.sh /root/msfscript.sh

RUN bash /root/msfscript.sh

CMD ["bash"]
