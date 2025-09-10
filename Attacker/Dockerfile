FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install net-tools -y && \
    apt-get install nmap -y && \
    apt-get install curl -y && \
    apt-get install gpg -y && \
    apt-get install ssh -y && \
    apt-get install telnet -y && \
    apt-get install git -y

WORKDIR /root

RUN git clone https://gitlab.com/exploit-database/exploitdb.git /opt/exploit-database && \
    ln -sf /opt/exploit-database/searchsploit /usr/local/bin/searchsploit && \
    curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall  && \
    chmod 755 msfinstall && \
    /root/msfinstall && \
    rm /root/*

COPY user.txt /root/user.txt

COPY password.txt /root/password.txt

CMD ["bash"]
