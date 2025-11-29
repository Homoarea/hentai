import typer
from rich import print
from rich.console import Console
from rich.table import Table

data = {
    "name": "Rick",
    "age": 42,
    "items": [{"name": "Portal Gun"}, {"name": "Plumbus"}],
    "active": True,
    "affiliation": None,
}

console=Console()

def main():
    print("helloworld")
    print(data)
    print("[bold red]Alert![/bold red] [green]Portal gun[/green] shooting! :boom:")

    table = Table("Name", "Item")
    table.add_row("[bold red]Rick[/bold red]", "Portal Gun")
    table.add_row("Morty", "Plumbus")
    console.print(table)
    
    from rich.prompt import Prompt
    name = Prompt.ask("Enter your name")
    print(name)
    
    from rich.panel import Panel
    print(Panel("Hello, [red]World!", title="Welcome", subtitle="Thank you"))


if __name__=="__main__":
    typer.run(main)