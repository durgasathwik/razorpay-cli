import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("device-activities")
def device_activities():
    """Manage Razorpay device activities."""
    pass


@device_activities.command("create")
@data_option
@click.option(
    "--device-mode",
    type=click.Choice(["wired", "wireless"], case_sensitive=False),
    default=None,
    help="Device mode (wired or wireless).",
)
@pretty_option
def create_device_activity(data, device_mode, pretty):
    """Create a new device activity."""
    try:
        client = get_client()
        if device_mode is not None:
            data["device_mode"] = device_mode
        result = client.device_activity.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@device_activities.command("status")
@click.argument("activity_id")
@click.option(
    "--device-mode",
    type=click.Choice(["wired", "wireless"], case_sensitive=False),
    default=None,
    help="Device mode (wired or wireless).",
)
@pretty_option
def get_device_activity_status(activity_id, device_mode, pretty):
    """Get the status of a device activity by ID."""
    try:
        client = get_client()
        kwargs = {}
        if device_mode is not None:
            kwargs["device_mode"] = device_mode
        result = client.device_activity.get_status(activity_id, **kwargs)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
