import socket
from flask import Flask, render_template_string

app = Flask(__name__)

# Basic HTML template to display the IPs with Tailwind CSS
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Container IPs</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
      body { font-family: 'Inter', sans-serif; }
    </style>
</head>
<body class="bg-gray-100 flex items-center justify-center min-h-screen">
    <div class="bg-white p-8 rounded-lg shadow-lg max-w-lg w-full text-center">
        <h1 class="text-3xl font-bold text-gray-800 mb-4">Container IP Addresses</h1>
        <p class="text-gray-600 mb-6">These IPs are discoverable on the 'secured-network' within Docker.</p>
        <div class="space-y-4">
            <div class="bg-gray-200 p-4 rounded-md">
                <h2 class="text-lg font-semibold text-gray-700">Metasploitable</h2>
                <p class="text-xl font-mono text-gray-900 mt-2">{{ metasploitable_ip }}</p>
            </div>
            <div class="bg-gray-200 p-4 rounded-md">
                <h2 class="text-lg font-semibold text-gray-700">Attacker</h2>
                <p class="text-xl font-mono text-gray-900 mt-2">{{ attacker_ip }}</p>
            </div>
        </div>
        <p class="text-sm text-gray-500 mt-6">
            IP addresses are dynamically assigned by Docker and may change on rebuild.
        </p>
    </div>
</body>
</html>
"""

@app.route('/')
def get_ips():
    try:
        # Resolve the service hostnames to their IP addresses within the Docker network
        attacker_ip = socket.gethostbyname('attacker')
    except socket.gaierror:
        attacker_ip = "Not Found"

    try:
        metasploitable_ip = socket.gethostbyname('metasploitable')
    except socket.gaierror:
        metasploitable_ip = "Not Found"

    return render_template_string(
        HTML_TEMPLATE,
        attacker_ip=attacker_ip,
        metasploitable_ip=metasploitable_ip
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
