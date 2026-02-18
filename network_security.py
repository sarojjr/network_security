# This beginner project demonstrates how Python can be used
# to perform simple network security checks.

# Features:
# - Checks HTTPS/TLS security of websites
# - Uses sockets and SSL libraries
# - Demonstrates loops, functions, and file output

import socket
import ssl
from datetime import datetime

# Function: check_secure_connection
# Attempts to create a secure TLS connection to a website

def check_secure_connection(host, port=443):
    context = ssl.create_default_context()
    result = {}

    print(f"Checking: {host}")

    try:
        # Create TCP connection
        with socket.create_connection((host, port), timeout=5) as sock:
            # Wrap socket with SSL encryption
            with context.wrap_socket(sock, server_hostname=host) as secure_sock:
                protocol = secure_sock.version()
                print("  Secure connection established")
                print("  Protocol:", protocol)

                result["host"] = host
                result["status"] = "Secure"
                result["protocol"] = protocol

    except Exception as e:
        print("  Connection failed")
        result["host"] = host
        result["status"] = "Failed"
        result["protocol"] = "N/A"

    print("-" * 40)
    return result

# Function: save_results
# Saves results into a simple text report

def save_results(results, filename="security_report.txt"):
    with open(filename, "w") as file:
        file.write("Simple Network Security Report\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        for item in results:
            file.write(f"Website: {item['host']}\n")
            file.write(f"Status: {item['status']}\n")
            file.write(f"Protocol: {item['protocol']}\n")
            file.write("-" * 30 + "\n")

    print(f"Report saved to {filename}")

# Main Program

# List of websites to test
websites = [
    "google.com",
    "github.com",
    "example.com",
    "python.org",
    "wikipedia.org"
]

print("=== Simple Network Security Checker ===\n")

results = []

# Loop through websites and check security
for site in websites:
    output = check_secure_connection(site)
    results.append(output)

# Save results to file
save_results(results)

print("\nFinished checking all websites.")
