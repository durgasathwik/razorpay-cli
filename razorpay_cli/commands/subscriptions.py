import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def subscriptions():
    """Manage Razorpay subscriptions."""
    pass


@subscriptions.command("list")
@click.option("--data", default="{}", help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_subscriptions(data, pretty):
    """List all subscriptions."""
    try:
        client = get_client()
        result = client.subscription.all(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("fetch")
@click.argument("subscription_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_subscription(subscription_id, pretty):
    """Fetch a subscription by ID."""
    try:
        client = get_client()
        result = client.subscription.fetch(subscription_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("create")
@click.option("--data", required=True, help="JSON payload for subscription creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_subscription(data, pretty):
    """Create a new subscription."""
    try:
        client = get_client()
        result = client.subscription.create(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("edit")
@click.argument("subscription_id")
@click.option("--data", required=True, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_subscription(subscription_id, data, pretty):
    """Edit an existing subscription."""
    try:
        client = get_client()
        result = client.subscription.edit(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("pause")
@click.argument("subscription_id")
@click.option("--data", default="{}", help="JSON payload for pause options")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def pause_subscription(subscription_id, data, pretty):
    """Pause an active subscription."""
    try:
        client = get_client()
        result = client.subscription.pause(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("resume")
@click.argument("subscription_id")
@click.option("--data", default="{}", help="JSON payload for resume options")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def resume_subscription(subscription_id, data, pretty):
    """Resume a paused subscription."""
    try:
        client = get_client()
        result = client.subscription.resume(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("cancel")
@click.argument("subscription_id")
@click.option("--data", default="{}", help="JSON payload for cancel options")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def cancel_subscription(subscription_id, data, pretty):
    """Cancel a subscription."""
    try:
        client = get_client()
        result = client.subscription.cancel(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("pending-update")
@click.argument("subscription_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def pending_update(subscription_id, pretty):
    """Fetch the pending update for a subscription."""
    try:
        client = get_client()
        result = client.subscription.pending_update(subscription_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("cancel-changes")
@click.argument("subscription_id")
@click.option("--data", default="{}", help="JSON payload for cancel-changes options")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def cancel_changes(subscription_id, data, pretty):
    """Cancel scheduled changes on a subscription."""
    try:
        client = get_client()
        result = client.subscription.cancel_scheduled_changes(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("add-addon")
@click.argument("subscription_id")
@click.option("--data", required=True, help="JSON payload for the add-on")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def add_addon(subscription_id, data, pretty):
    """Add an add-on to a subscription."""
    try:
        client = get_client()
        result = client.subscription.createAddon(subscription_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@subscriptions.command("delete-offer")
@click.argument("subscription_id")
@click.argument("offer_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_offer(subscription_id, offer_id, pretty):
    """Delete an offer linked to a subscription."""
    try:
        client = get_client()
        result = client.subscription.delete_offer(subscription_id, offer_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
