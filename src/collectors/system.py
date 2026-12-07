from dataclasses import dataclass, asdict
import platform
import psutil
import time


@dataclass
class SystemStatus:
    hostname: str
    os: str
    cpu_percent: float
    memory_percent: float
    memory_total_gb: float
    memory_available_gb: float
    disk_percent: float
    disk_total_gb: float
    disk_available_gb: float
    network_speed: float
    network_sent1: float
    network_recv1: float
    network_sent2: float
    network_recv2: float
    network_sent: float
    network_recv: float
    network_percent: float
    network_current: float
    

    def to_dict(self) -> dict:
        return asdict(self)


def collect_system_status() -> SystemStatus:
    memory = psutil.virtual_memory()
    disk_path = "C:\\" if platform.system() == "Windows" else "/"
    disk = psutil.disk_usage(disk_path)
    network_interfaces = psutil.net_if_stats()
    network_stats = next(
        (stats for name, stats in network_interfaces.items()
         if name != "lo" and stats.isup),
         next(iter(network_interfaces.values()))
    )
    network_io1 = psutil.net_io_counters()
    time.sleep(1)
    network_io2 = psutil.net_io_counters()
    network_sent=round(
        (network_io2.bytes_sent - network_io1.bytes_sent) * 8 / 1_000_000, 4
    )
    network_recv=round(
        (network_io2.bytes_recv - network_io1.bytes_recv) * 8 / 1_000_000, 4
    )
    network_current=max(network_sent, network_recv)
    network_percent=round(
    network_current / network_stats.speed * 100, 2
            )
    return SystemStatus(
        hostname=platform.node(),
        os=f"{platform.system()} {platform.release()}",
        cpu_percent=psutil.cpu_percent(interval=1),
        memory_percent=memory.percent,
        memory_total_gb=round(memory.total / 1024**3, 2),
        memory_available_gb=round(memory.available / 1024**3, 2),
        disk_percent=disk.percent,
        disk_total_gb=round(disk.total / 1024**3, 2),
        disk_available_gb=round(disk.free / 1024**3, 2),
        network_speed=network_stats.speed,
        network_sent1=round(network_io1.bytes_sent / 1024**2),
        network_recv1=round(network_io1.bytes_recv / 1024**2),
        network_sent2=round(network_io2.bytes_sent / 1024**2),
        network_recv2=round(network_io2.bytes_recv / 1024**2),
        network_sent=network_sent,
        network_recv=network_recv,
        network_current=network_current,
        network_percent=network_percent,
      
        

        )
