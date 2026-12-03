from flask import Flask, render_template
from src.collectors.system import collect_system_status

app = Flask(__name__)

@app.route("/")
def home():
    status = collect_system_status()
    return render_template(
        "dashboard.html",
        cpu=status.cpu_percent,
        memory=status.memory_percent,
        disk=status.disk_percent,
        network=status.network_percent
    )
@app.route("/api/status")
def api_status():
    status = collect_system_status()

    return {
        "cpu": status.cpu_percent,
        "memory": status.memory_percent,
        "disk": status.disk_percent,
        "network": status.network_percent
    }