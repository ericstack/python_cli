import click


posts = [
    {"id": 1, "title": "Hello World"},
    {"id": 2, "title": "Another Post"}
]

@click.group()
def post():
    """Manage posts."""
    pass

@post.command()
@click.argument("title")
def create(title):
    """Create a new post."""
    new_id = posts[-1]["id"] + 1 if posts else 1
    posts.append({"id": new_id, "title": title})
    click.echo(f"✔ Post created (ID: {new_id}): {title}")

@post.command()
def list():
    """List posts."""
    # Example: replace with real logic
    click.echo("📄 Posts:")
    for p in posts:
        click.echo(f" {p['id']}. {p['title']}")

@post.command()
@click.argument("post_id", type=int)
@click.argument("new_title")
def edit(post_id, new_title):
    """Edit an existing post."""
    for p in posts:
        if p["id"] == post_id:
            old_title = p["title"]
            p["title"] = new_title
            click.echo(f"✏️  Post {post_id} updated:")
            click.echo(f"    Old: {old_title}")
            click.echo(f"    New: {new_title}")
            return

    click.echo(f"❌ Post with ID {post_id} not found.")