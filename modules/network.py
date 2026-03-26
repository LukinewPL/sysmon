from rich.panel import Panel
from rich.console import Console
import requests

def show_network():
    url = "https://ipapi.co/json/"
    
    try:
        response = requests.get(url, timeout=5)
        ip_config = response.json()
        
        console = Console()
        ip_panel = Panel(f'IP: {ip_config["ip"]}\nMiasto: {ip_config["city"]}\nKraj: {ip_config["country"]}\nOperator: {ip_config["org"]}\nStrefa czasowa: {ip_config["timezone"]}', title="IP Config")
        console.print(ip_panel)
    
    except requests.exceptions.ConnectionError:
        console.print("Błąd połączenia")
    except requests.exceptions.Timeout:
        console.print("Serwer nie odpowiedział")
    except requests.exceptions.RequestException:
        console.print("Błąd")
    except Exception as e:
        console.print(f"Inny błąd: {e}")