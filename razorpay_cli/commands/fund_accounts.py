import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("fund-accounts")
def fund_accounts():
    """Manage Razorpay fund accounts."""
    pass


@fund_accounts.command("list")
@data_option
@pretty_option
def list_fund_accounts(data, pretty):
    """List all fund accounts."""
    try:
        client = get_client()
        result = client.fund_account.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@fund_accounts.command("create")
@data_option
@pretty_option
def create_fund_account(data, pretty):
    """Create a new fund account."""
    try:
        client = get_client()
        result = client.fund_account.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
