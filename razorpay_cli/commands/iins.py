import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def iins():
    """Manage Razorpay IINs (Issuer Identification Numbers)."""
    pass


@iins.command("fetch")
@click.argument("token_iin")
@pretty_option
def fetch_iin(token_iin, pretty):
    """Fetch an IIN by token IIN."""
    try:
        client = get_client()
        result = client.iin.fetch(token_iin)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@iins.command("list")
@data_option
@pretty_option
def list_iins(data, pretty):
    """List all IINs."""
    try:
        client = get_client()
        result = client.iin.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
