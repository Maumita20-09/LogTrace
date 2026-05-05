from flask import Flask, render_template, request
import re

app = Flask(__name__)

def analyze_logs(file):
    content = file.read().decode("utf-8")
    lines = content.split("\n")

    failed_logins = 0
    errors = 0
    ips = {}

    for line in lines:

        if "failed" in line.lower():
            failed_logins += 1

        if "error" in line.lower():
            errors += 1

        found_ips = re.findall(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', line)
        for ip in found_ips:
            ips[ip] = ips.get(ip, 0) + 1

    suspicious_ips = {ip: count for ip, count in ips.items() if count > 5}

    return {
        "failed_logins": failed_logins,
        "errors": errors,
        "ips": ips,
        "suspicious_ips": suspicious_ips
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        file = request.files["logfile"]
        result = analyze_logs(file)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)