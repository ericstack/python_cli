import click
from commands.post import post
from commands.cache import cache

@click.group()
def cli():
    """A simple WP-CLI–style tool built in Python."""
    pass

# Register subcommands
cli.add_command(post)
cli.add_command(cache)

if __name__ == "__main__":
    cli()
