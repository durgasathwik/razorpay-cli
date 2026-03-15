import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def items():
    """Manage Razorpay items."""
    pass


@items.command("list")
@data_option
@pretty_option
def list_items(data, pretty):
    """List all items."""
    try:
        client = get_client()
        result = client.item.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@items.command("fetch")
@click.argument("item_id")
@pretty_option
def fetch_item(item_id, pretty):
    """Fetch an item by ID."""
    try:
        client = get_client()
        result = client.item.fetch(item_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@items.command("create")
@data_option
@pretty_option
def create_item(data, pretty):
    """Create a new item."""
    try:
        client = get_client()
        result = client.item.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@items.command("edit")
@click.argument("item_id")
@data_option
@pretty_option
def edit_item(item_id, data, pretty):
    """Edit an existing item."""
    try:
        client = get_client()
        result = client.item.edit(item_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@items.command("delete")
@click.argument("item_id")
@pretty_option
def delete_item(item_id, pretty):
    """Delete an item by ID."""
    try:
        client = get_client()
        result = client.item.delete(item_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
