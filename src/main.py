import json
import datetime

from collectors.system import collect_system_status
from analyzer.health import analyze_usage
from logger import write_log

def main():

    # 1. 설정 파일 읽기
    with open("./config/thresholds.json", "r") as file:
        thresholds = json.load(file)
    
    while True:

    # 2. 현재 시스템 상태 수집
        status = collect_system_status()

    # 3. CPU 상태 분석
        cpu_status = analyze_usage(
            status.cpu_percent,
            thresholds["warning"],
            thresholds["critical"]
    )

    # 4. Memory 상태 분석
        memory_status = analyze_usage(
            status.memory_percent,
            thresholds["warning"],
            thresholds["critical"]
    )

    # 5. Disk 상태 분석
        disk_status = analyze_usage(
            status.disk_percent,
            thresholds["warning"],
            thresholds["critical"]
    )
    
    
    # 6. Network 상태 분석
        network_status = analyze_usage(
            status.network_speed,
            thresholds["warning"],
            thresholds["critical"]
    )
    
    # 7. 결과 출력
        print("=== System Health Analyzer ===")

        for key, value in status.to_dict().items():
            print(f"{key:20}: {value}")

        print(f"{'cpu_status':20}: {cpu_status}")
        write_log(f"CPU: {status.cpu_percent}% / {cpu_status}")
        print(f"{'memory_status':20}: {memory_status}")
        write_log(f"MEMORY: {status.memory_percent}% / {memory_status}")
        print(f"{'disk_status':20}: {disk_status}")
        write_log(f"DISK: {status.disk_percent}% / {disk_status}")
        print(f"{'network_status':20}: {network_status}")
        write_log(
            f"NETWORK: {status.network_current} Mbps / {status.network_percent}%"
            )

if __name__ == "__main__":
    main()