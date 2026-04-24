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


def parse_json(*args):
    """Parse a JSON string into a dict.

    Works both as a Click callback ``(ctx, param, value)`` and as a plain
    helper ``(value,)`` so command modules can either attach it via
    ``callback=parse_json`` or call it inline. Returns ``{}`` for empty /
    ``None`` input. Dicts pass through unchanged so double-calls are safe.
    """
    if len(args) == 1:
        value = args[0]
    elif len(args) >= 3:
        # Click callback form: (ctx, param, value)
        value = args[2]
    else:
        raise TypeError(
            f"parse_json() takes 1 arg (value) or 3 args (ctx, param, value); got {len(args)}"
        )

    if not value:
        return {}
    if isinstance(value, dict):
        return value
    try:
        return json.loads(value)
    except json.JSONDecodeError as e:
        raise click.BadParameter(f"Invalid JSON: {e}")


# Shared options used across many commands
pretty_option = click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
data_option = click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.", expose_value=True)
