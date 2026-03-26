import click
from modules.info import show_info
from modules.network import show_network
from modules.resources import show_resources

@click.group()
def cli():
    pass

@cli.command()
def info():
    show_info()

@cli.command()
def network():
    show_network()

@cli.command()
def resources():
    show_resources()

if __name__ == "__main__":
    cli()