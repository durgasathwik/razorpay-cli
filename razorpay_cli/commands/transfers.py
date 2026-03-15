import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def transfers():
    """Manage Razorpay transfers."""
    pass


@transfers.command("list")
@data_option
@pretty_option
def list_transfers(data, pretty):
    """List all transfers."""
    try:
        client = get_client()
        result = client.transfer.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@transfers.command("fetch")
@click.argument("transfer_id")
@pretty_option
def fetch_transfer(transfer_id, pretty):
    """Fetch a transfer by ID."""
    try:
        client = get_client()
        result = client.transfer.fetch(transfer_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@transfers.command("create")
@data_option
@pretty_option
def create_transfer(data, pretty):
    """Create a new transfer."""
    try:
        client = get_client()
        result = client.transfer.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@transfers.command("edit")
@click.argument("transfer_id")
@data_option
@pretty_option
def edit_transfer(transfer_id, data, pretty):
    """Edit an existing transfer."""
    try:
        client = get_client()
        result = client.transfer.edit(transfer_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@transfers.command("reverse")
@click.argument("transfer_id")
@data_option
@pretty_option
def reverse_transfer(transfer_id, data, pretty):
    """Reverse a transfer."""
    try:
        client = get_client()
        result = client.transfer.reverse(transfer_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@transfers.command("reversals")
@click.argument("transfer_id")
@pretty_option
def list_reversals(transfer_id, pretty):
    """List all reversals for a transfer."""
    try:
        client = get_client()
        result = client.transfer.reversals(transfer_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
