import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("qr-codes")
def qr_codes():
    """Manage Razorpay QR codes."""
    pass


@qr_codes.command("list")
@data_option
@pretty_option
def list_qr_codes(data, pretty):
    """List all QR codes."""
    try:
        client = get_client()
        result = client.qrcode.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@qr_codes.command("fetch")
@click.argument("qrcode_id")
@pretty_option
def fetch_qr_code(qrcode_id, pretty):
    """Fetch a QR code by ID."""
    try:
        client = get_client()
        result = client.qrcode.fetch(qrcode_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@qr_codes.command("create")
@data_option
@pretty_option
def create_qr_code(data, pretty):
    """Create a new QR code."""
    try:
        client = get_client()
        result = client.qrcode.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@qr_codes.command("close")
@click.argument("qrcode_id")
@pretty_option
def close_qr_code(qrcode_id, pretty):
    """Close a QR code."""
    try:
        client = get_client()
        result = client.qrcode.close(qrcode_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@qr_codes.command("payments")
@click.argument("qrcode_id")
@pretty_option
def list_qr_code_payments(qrcode_id, pretty):
    """List all payments for a QR code."""
    try:
        client = get_client()
        result = client.qrcode.fetch_all_payments(qrcode_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
