import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def refunds():
    """Manage Razorpay refunds."""
    pass


@refunds.command("list")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def list_refunds(data, pretty):
    """Fetch all refunds."""
    try:
        client = get_client()
        result = client.refund.all(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@refunds.command("fetch")
@click.argument("refund_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_refund(refund_id, pretty):
    """Fetch a single refund by ID."""
    try:
        client = get_client()
        result = client.refund.fetch(refund_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@refunds.command("create")
@click.option("--payment-id", required=True, help="Payment ID to refund.")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def create_refund(payment_id, data, pretty):
    """Create a refund for a payment."""
    try:
        client = get_client()
        payload = data or {}
        payload["payment_id"] = payment_id
        result = client.refund.create(payload)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@refunds.command("edit")
@click.argument("refund_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def edit_refund(refund_id, data, pretty):
    """Edit a refund."""
    try:
        client = get_client()
        result = client.refund.edit(refund_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))
