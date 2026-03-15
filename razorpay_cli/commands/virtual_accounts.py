import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("virtual-accounts")
def virtual_accounts():
    """Manage Razorpay virtual accounts."""
    pass


@virtual_accounts.command("list")
@data_option
@pretty_option
def list_virtual_accounts(data, pretty):
    """List all virtual accounts."""
    try:
        client = get_client()
        result = client.virtual_account.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("fetch")
@click.argument("virtual_account_id")
@pretty_option
def fetch_virtual_account(virtual_account_id, pretty):
    """Fetch a virtual account by ID."""
    try:
        client = get_client()
        result = client.virtual_account.fetch(virtual_account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("create")
@data_option
@pretty_option
def create_virtual_account(data, pretty):
    """Create a new virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("close")
@click.argument("virtual_account_id")
@data_option
@pretty_option
def close_virtual_account(virtual_account_id, data, pretty):
    """Close a virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.close(virtual_account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("payments")
@click.argument("virtual_account_id")
@pretty_option
def list_virtual_account_payments(virtual_account_id, pretty):
    """List all payments for a virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.payments(virtual_account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("add-receiver")
@click.argument("virtual_account_id")
@data_option
@pretty_option
def add_receiver(virtual_account_id, data, pretty):
    """Add a receiver to a virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.add_receiver(virtual_account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("add-payer")
@click.argument("virtual_account_id")
@data_option
@pretty_option
def add_payer(virtual_account_id, data, pretty):
    """Add an allowed payer to a virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.add_allowed_player(virtual_account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@virtual_accounts.command("delete-payer")
@click.argument("virtual_account_id")
@click.argument("allowed_player_id")
@pretty_option
def delete_payer(virtual_account_id, allowed_player_id, pretty):
    """Delete an allowed payer from a virtual account."""
    try:
        client = get_client()
        result = client.virtual_account.delete_allowed_player(virtual_account_id, allowed_player_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
