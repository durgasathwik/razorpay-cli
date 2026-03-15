import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def products():
    """Manage Razorpay products."""
    pass


@products.command("request-config")
@click.argument("account_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for product configuration request")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def request_product_config(account_id, data, pretty):
    """Request product configuration for an account."""
    try:
        client = get_client()
        result = client.product.requestProductConfiguration(account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@products.command("fetch")
@click.argument("account_id")
@click.argument("product_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_product(account_id, product_id, pretty):
    """Fetch a product by ID for an account."""
    try:
        client = get_client()
        result = client.product.fetch(account_id, product_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@products.command("edit")
@click.argument("account_id")
@click.argument("product_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_product(account_id, product_id, data, pretty):
    """Edit a product configuration for an account."""
    try:
        client = get_client()
        result = client.product.edit(account_id, product_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@products.command("fetch-tnc")
@click.argument("product_name")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_tnc(product_name, pretty):
    """Fetch terms and conditions for a product."""
    try:
        client = get_client()
        result = client.product.fetchTnc(product_name)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
