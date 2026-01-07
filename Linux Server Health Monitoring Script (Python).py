import psutil
from datetime import datetime

with open("server_health.log", "a") as f:
    f.write(f"\n{datetime.now()}\n")
    f.write(f"CPU Usage: {psutil.cpu_percent()}%\n")
    f.write(f"Memory Usage: {psutil.virtual_memory().percent}%\n")
    f.write(f"Disk Usage: {psutil.disk_usage('/').percent}%\n")
