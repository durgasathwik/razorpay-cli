import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def documents():
    """Manage Razorpay documents."""
    pass


@documents.command("create")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for document creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_document(data, pretty):
    """Create a new document."""
    try:
        client = get_client()
        result = client.document.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@documents.command("fetch")
@click.argument("dispute_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_document(dispute_id, pretty):
    """Fetch a document by dispute ID."""
    try:
        client = get_client()
        result = client.document.fetch(dispute_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
