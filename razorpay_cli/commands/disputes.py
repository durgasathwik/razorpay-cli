import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def disputes():
    """Manage Razorpay disputes."""
    pass


@disputes.command("list")
@click.option("--data", default=None, callback=parse_json, help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_disputes(data, pretty):
    """List all disputes."""
    try:
        client = get_client()
        result = client.dispute.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@disputes.command("fetch")
@click.argument("dispute_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_dispute(dispute_id, pretty):
    """Fetch a dispute by ID."""
    try:
        client = get_client()
        result = client.dispute.fetch(dispute_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@disputes.command("accept")
@click.argument("dispute_id")
@click.option("--data", default=None, callback=parse_json, help="JSON payload for accepting the dispute")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def accept_dispute(dispute_id, data, pretty):
    """Accept a dispute."""
    try:
        client = get_client()
        result = client.dispute.accept(dispute_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@disputes.command("contest")
@click.argument("dispute_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for contesting the dispute")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def contest_dispute(dispute_id, data, pretty):
    """Contest a dispute."""
    try:
        client = get_client()
        result = client.dispute.contest(dispute_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
