"""
Project Management CLI - Summative Lab
Uses click for commands and rich for pretty tables.
"""
import click
from rich.console import Console
from rich.table import Table
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import load_data, save_data

console = Console()
DATA = load_data() # Load once at startup

@click.group()
def cli():
    """Project Management CLI. Manage users, projects, and tasks."""
    pass

@cli.command()
@click.option("--name", prompt="User name", help="Full name of user")
@click.option("--email", prompt="Email", help="User email address")
def add_user(name, email):
    """Add a new user to the system."""
    try:
        user = User(name, email)
        DATA["users"].append(user)
        save_data(DATA)
        console.print(f"[green]✓ User added:[/green] {user}")
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")

@cli.command()
def list_users():
    """Display all users in a table."""
    if not DATA["users"]:
        console.print("[yellow]No users found. Add one with 'add-user'[/yellow]")
        return
    
    table = Table(title="All Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email")
    table.add_column("Projects", justify="right")
    
    for user in DATA["users"]:
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects))
        )
    
    console.print(table)

@cli.command()
@click.option("--title", prompt="Project title")
@click.option("--desc", prompt="Description")
@click.option("--due", prompt="Due date YYYY-MM-DD")
@click.option("--user-id", type=int, prompt="Owner user ID")
def add_project(title, desc, due, user_id):
    """Add a new project to a user."""
    # Validate user exists
    user = next((u for u in DATA["users"] if u.id == user_id), None)
    if not user:
        console.print(f"[red]Error:[/red] User ID {user_id} not found")
        return
    
    try:
        project = Project(title, desc, due, user_id)
        user.add_project(project)
        DATA["projects"].append(project)
        save_data(DATA)
        console.print(f"[green]✓ Project added:[/green] {project}")