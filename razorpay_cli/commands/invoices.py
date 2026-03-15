import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def invoices():
    """Manage Razorpay invoices."""
    pass


@invoices.command("list")
@click.option("--data", default="{}", help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_invoices(data, pretty):
    """List all invoices."""
    try:
        client = get_client()
        result = client.invoice.all(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("fetch")
@click.argument("invoice_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_invoice(invoice_id, pretty):
    """Fetch an invoice by ID."""
    try:
        client = get_client()
        result = client.invoice.fetch(invoice_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("create")
@click.option("--data", required=True, help="JSON payload for invoice creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_invoice(data, pretty):
    """Create a new invoice."""
    try:
        client = get_client()
        result = client.invoice.create(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("edit")
@click.argument("invoice_id")
@click.option("--data", required=True, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_invoice(invoice_id, data, pretty):
    """Edit an existing invoice."""
    try:
        client = get_client()
        result = client.invoice.edit(invoice_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("issue")
@click.argument("invoice_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def issue_invoice(invoice_id, pretty):
    """Issue (finalise and send) an invoice."""
    try:
        client = get_client()
        result = client.invoice.issue(invoice_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("delete")
@click.argument("invoice_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_invoice(invoice_id, pretty):
    """Delete a draft invoice."""
    try:
        client = get_client()
        result = client.invoice.delete(invoice_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("cancel")
@click.argument("invoice_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def cancel_invoice(invoice_id, pretty):
    """Cancel an issued invoice."""
    try:
        client = get_client()
        result = client.invoice.cancel(invoice_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@invoices.command("notify")
@click.argument("invoice_id")
@click.option(
    "--medium",
    required=True,
    type=click.Choice(["email", "sms"], case_sensitive=False),
    help="Notification medium: email or sms",
)
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def notify_invoice(invoice_id, medium, pretty):
    """Send a notification for an invoice via email or SMS."""
    try:
        client = get_client()
        result = client.invoice.notify_by(invoice_id, medium)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
