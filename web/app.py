import json
from flask import Flask, render_template, request
from src.collectors.system import collect_system_status
from src.analyzer.health import analyze_usage
from src.database import save_metrics, get_recent_metrics, get_metrics_by_time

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
    with open("src/config/thresholds.json", "r") as file:
        thresholds = json.load(file)
    status = collect_system_status()
    save_metrics(
        status.cpu_percent,
        status.memory_percent,
        status.disk_percent,
        status.network_percent
    )
    cpu_status = analyze_usage(
        status.cpu_percent,
        thresholds["warning"],
        thresholds["critical"]
        )
    memory_status = analyze_usage(
        status.memory_percent,
        thresholds["warning"],
        thresholds["critical"]
    )
    disk_status = analyze_usage(
        status.disk_percent,
        thresholds["warning"],
        thresholds["critical"]
    )
    network_status = analyze_usage(
        status.network_percent,
        thresholds["warning"],
        thresholds["critical"]
    )

    return {
        "cpu": status.cpu_percent,
        "cpu_status": cpu_status,
        "memory": status.memory_percent,
        "memory_status": memory_status,
        "disk": status.disk_percent,
        "disk_status": disk_status,
        "network": status.network_percent,
        "network_status": network_status
    }

@app.route("/api/history")
def api_history():
    start_time = request.args.get("start")
    end_time = request.args.get("end")

    if start_time and end_time:
        start_time = start_time.replace("T", " ")
        end_time = end_time.replace("T", " ")

        rows = get_metrics_by_time(start_time, end_time)
    else:
        rows = get_recent_metrics(20)

    return [
        {
            "timestamp": row[0],
            "cpu": row[1],
            "memory": row[2],
            "disk": row[3],
            "network": row[4]
        }
        for row in rows
    ]
    
@app.route("/history")
def history():
    return render_template("history.html")