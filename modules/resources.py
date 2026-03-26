from rich.console import Console
from rich.table import Table
from rich.progress_bar import ProgressBar
import psutil

def show_resources():
    resource_table = Table(title="Zasoby systemowe")
    resource_table.add_column("Zasób")
    resource_table.add_column("Użycie")
    resource_table.add_column("Pasek")
    
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_cores = psutil.cpu_count()
    
    ram = psutil.virtual_memory()

    disk = psutil.disk_usage('/')
    
    if not hasattr(psutil, 'sensors_temperatures') or not psutil.sensors_temperatures():
        temp_str = "niedostępne (macOS)"
    
    battery = psutil.sensors_battery()
    battery_state = "Ładowanie"
    if not battery.power_plugged:
        battery_state = "Praca na baterii"
    
    resource_table.add_row("CPU", f"Użycie: {cpu_usage}%. Liczba rdzeni: {cpu_cores}", ProgressBar(total=100, completed=cpu_usage, width=20))
    resource_table.add_row("RAM", f"{round((ram.used / (1024 ** 3)), 2)}/{round((ram.total / (1024 ** 3)), 2)} GB", ProgressBar(total=100, completed=ram.percent, width=20))
    resource_table.add_row("Dysk", f"{round((disk.used / (1024 ** 3)), 2)}/{round((disk.total / (1024 ** 3)), 2)} GB", ProgressBar(total=100, completed=disk.percent, width=20))
    resource_table.add_row("Temperatury", temp_str, "")
    resource_table.add_row("Bateria", f"Stan baterii: {battery_state}", ProgressBar(total=100, completed=battery.percent, width=20))
    
    console = Console()
    console.print(resource_table)