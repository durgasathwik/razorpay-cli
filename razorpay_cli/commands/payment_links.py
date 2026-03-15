import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("payment-links")
def payment_links():
    """Manage Razorpay payment links."""
    pass


@payment_links.command("list")
@data_option
@pretty_option
def list_payment_links(data, pretty):
    """List all payment links."""
    try:
        client = get_client()
        result = client.payment_link.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@payment_links.command("fetch")
@click.argument("payment_link_id")
@pretty_option
def fetch_payment_link(payment_link_id, pretty):
    """Fetch a payment link by ID."""
    try:
        client = get_client()
        result = client.payment_link.fetch(payment_link_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@payment_links.command("create")
@data_option
@pretty_option
def create_payment_link(data, pretty):
    """Create a new payment link."""
    try:
        client = get_client()
        result = client.payment_link.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@payment_links.command("edit")
@click.argument("payment_link_id")
@data_option
@pretty_option
def edit_payment_link(payment_link_id, data, pretty):
    """Edit an existing payment link."""
    try:
        client = get_client()
        result = client.payment_link.edit(payment_link_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@payment_links.command("cancel")
@click.argument("payment_link_id")
@pretty_option
def cancel_payment_link(payment_link_id, pretty):
    """Cancel a payment link."""
    try:
        client = get_client()
        result = client.payment_link.cancel(payment_link_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@payment_links.command("notify")
@click.argument("payment_link_id")
@click.option(
    "--medium",
    required=True,
    type=click.Choice(["sms", "email"], case_sensitive=False),
    help="Notification medium: sms or email.",
)
@pretty_option
def notify_payment_link(payment_link_id, medium, pretty):
    """Send a notification for a payment link via sms or email."""
    try:
        client = get_client()
        result = client.payment_link.notifyBy(payment_link_id, medium)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
