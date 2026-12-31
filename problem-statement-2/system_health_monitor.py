
import psutil
import platform
from datetime import datetime

# Monitoring thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80

LOG_FILE = "system_health.log"


def write_log(message):
    """Display and save alerts."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {message}"

    print(entry)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(entry + "\n")


def monitor_system():
    print("=" * 50)
    print("       SYSTEM HEALTH MONITORING")
    print("=" * 50)

    print("Operating System:", platform.system())

    # CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory usage
    memory = psutil.virtual_memory()
    memory_usage = memory.percent

    # Disk usage
    disk_path = "/" if platform.system() != "Windows" else "C:\\"
    disk = psutil.disk_usage(disk_path)
    disk_usage = disk.percent

    # Running processes
    processes = list(psutil.process_iter())
    process_count = len(processes)

    print(f"\nCPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage: {disk_usage}%")
    print(f"Running Processes: {process_count}")

    print("\nChecking health status...")

    alerts = []

    if cpu_usage > CPU_THRESHOLD:
        alerts.append(f"High CPU usage: {cpu_usage}%")

    if memory_usage > MEMORY_THRESHOLD:
        alerts.append(f"High Memory usage: {memory_usage}%")

    if disk_usage > DISK_THRESHOLD:
        alerts.append(f"High Disk usage: {disk_usage}%")

    if alerts:
        for alert in alerts:
            write_log("ALERT: " + alert)
    else:
        print("\nSystem Status: HEALTHY")
        write_log("System health is normal.")

    print("\nMonitoring completed.")
    print("=" * 50)


if __name__ == "__main__":
    try:
        monitor_system()
    except Exception as error:
        write_log(f"ERROR: Monitoring failed - {error}")
