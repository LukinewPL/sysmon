from rich.panel import Panel
from rich.console import Console
import platform
import sys
from datetime import datetime
import psutil

def show_info():
    system_name = "macOS" if platform.system() == "Darwin" else platform.system()
    if system_name == "macOS":
        system_version = platform.mac_ver()[0]
    else:
        system_version = platform.version()
    system_network_name = platform.node()
    
    python_version = sys.version
    
    time_now = datetime.now()
    time_from_boot = datetime.fromtimestamp(psutil.boot_time())
    system_uptime = time_now - time_from_boot
    system_uptime = system_uptime.total_seconds()
    system_uptime_hours = system_uptime // 3600
    system_uptime = system_uptime - (system_uptime_hours * 3600)
    system_uptime_minutes = system_uptime // 60
    
    console = Console()
    console.print(Panel(f"System: {system_name} {system_version}\nNetwork Name: {system_network_name}\nPython Version: {python_version}\nUptime: {system_uptime_hours}h {system_uptime_minutes}m", title="System Information"))