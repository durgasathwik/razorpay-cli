import json
import os
import sys

import click
import razorpay


def get_client() -> razorpay.Client:
    key_id = os.environ.get("RAZORPAY_KEY_ID")
    key_secret = os.environ.get("RAZORPAY_KEY_SECRET")
    if not key_id or not key_secret:
        raise click.ClickException(
            "RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET environment variables are required."
        )
    return razorpay.Client(auth=(key_id, key_secret))


def out(data, pretty: bool = False):
    """Print data as JSON."""
    if pretty:
        click.echo(json.dumps(data, indent=2, default=str))
    else:
        click.echo(json.dumps(data, default=str))


def parse_json(ctx, param, value):
    """Click callback to parse a JSON string option."""
    if not value:
        return {}
    try:
        return json.loads(value)
    except json.JSONDecodeError as e:
        raise click.BadParameter(f"Invalid JSON: {e}")


# Shared options used across many commands
pretty_option = click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
data_option = click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.", expose_value=True)
