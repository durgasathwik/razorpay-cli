import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def webhooks():
    """Manage Razorpay webhooks."""
    pass


@webhooks.command("list")
@click.option("--data", default=None, callback=parse_json, help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--account-id", default=None, help="Account ID for route-based access")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_webhooks(data, account_id, pretty):
    """List all webhooks."""
    try:
        client = get_client()
        result = client.webhook.all(data, account_id=account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@webhooks.command("create")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for webhook creation")
@click.option("--account-id", default=None, help="Account ID for route-based access")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_webhook(data, account_id, pretty):
    """Create a new webhook."""
    try:
        client = get_client()
        result = client.webhook.create(data, account_id=account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@webhooks.command("fetch")
@click.argument("webhook_id")
@click.option("--account-id", required=True, help="Account ID (required for fetch)")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_webhook(webhook_id, account_id, pretty):
    """Fetch a webhook by ID."""
    try:
        client = get_client()
        result = client.webhook.fetch(webhook_id, account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@webhooks.command("edit")
@click.argument("webhook_id")
@click.option("--account-id", required=True, help="Account ID (required for edit)")
@click.option("--data", required=True, callback=parse_json, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_webhook(webhook_id, account_id, data, pretty):
    """Edit an existing webhook."""
    try:
        client = get_client()
        result = client.webhook.edit(webhook_id, account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@webhooks.command("delete")
@click.argument("webhook_id")
@click.option("--account-id", required=True, help="Account ID (required for delete)")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_webhook(webhook_id, account_id, pretty):
    """Delete a webhook."""
    try:
        client = get_client()
        result = client.webhook.delete(webhook_id, account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
