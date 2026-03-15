import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def addons():
    """Manage Razorpay addons."""
    pass


@addons.command("list")
@data_option
@pretty_option
def list_addons(data, pretty):
    """List all addons."""
    try:
        client = get_client()
        result = client.addon.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@addons.command("fetch")
@click.argument("addon_id")
@pretty_option
def fetch_addon(addon_id, pretty):
    """Fetch an addon by ID."""
    try:
        client = get_client()
        result = client.addon.fetch(addon_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@addons.command("delete")
@click.argument("addon_id")
@pretty_option
def delete_addon(addon_id, pretty):
    """Delete an addon by ID."""
    try:
        client = get_client()
        result = client.addon.delete(addon_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
