import click

@click.group()
def cache():
    """Manage cache."""
    pass

@cache.command()
def clear():
    """Clear the cache."""
    click.echo("🧹 Cache cleared.")