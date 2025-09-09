import socket
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """
    Renders the home page and displays the IP addresses of the other containers.
    """
    try:
        attacker_ip = socket.gethostbyname('attacker')
    except socket.gaierror:
        attacker_ip = "Not Found"

    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"

    return render_template(
        'index.html',
        attacker_ip=attacker_ip,
        metasploitable_ip=metasploitable_ip
    )

@app.route('/page1')
def nmap():
    """
    Renders the page for Network Mapping (Nmap).
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"

    return render_template('page1.html', metasploitable_ip=metasploitable_ip)

@app.route('/page2')
def ftp():
    """
    Renders the page for File Transfer Protocol (FTP).
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"
    return render_template('page2.html', metasploitable_ip=metasploitable_ip)

@app.route('/page3')
def ssh():
    """
    Renders the page for Secured Shell (SSH).
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"
    return render_template('page3.html', metasploitable_ip=metasploitable_ip)

@app.route('/page4')
def telnet():
    """
    Renders the page for Telnet.
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"
    return render_template('page4.html', metasploitable_ip=metasploitable_ip)

@app.route('/page5')
def http():
    """
    Renders the page for HTTP Web Service.
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"
    return render_template('page5.html', metasploitable_ip=metasploitable_ip)

@app.route('/page6')
def samba():
    """
    Renders the page for SAMBA.
    """
    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"
    return render_template('page6.html', metasploitable_ip=metasploitable_ip)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

