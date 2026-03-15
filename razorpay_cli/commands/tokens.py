import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def tokens():
    """Manage Razorpay tokens."""
    pass


@tokens.command("list")
@click.argument("customer_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_tokens(customer_id, pretty):
    """List all tokens for a customer."""
    try:
        client = get_client()
        result = client.token.all(customer_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("fetch")
@click.argument("customer_id")
@click.argument("token_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_token(customer_id, token_id, pretty):
    """Fetch a specific token for a customer."""
    try:
        client = get_client()
        result = client.token.fetch(customer_id, token_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("create")
@click.option("--data", required=True, help="JSON payload for token creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_token(data, pretty):
    """Create a new token."""
    try:
        client = get_client()
        result = client.token.create(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("delete")
@click.argument("customer_id")
@click.argument("token_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_token(customer_id, token_id, pretty):
    """Delete a token for a customer."""
    try:
        client = get_client()
        result = client.token.delete(customer_id, token_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("cancel")
@click.argument("customer_id")
@click.argument("token_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def cancel_token(customer_id, token_id, pretty):
    """Cancel a token for a customer."""
    try:
        client = get_client()
        result = client.token.cancel(customer_id, token_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("fetch-token")
@click.option("--data", required=True, help="JSON payload to look up a token")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_token_by_data(data, pretty):
    """Fetch a token using a data payload."""
    try:
        client = get_client()
        result = client.token.fetchToken(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("delete-token")
@click.option("--data", required=True, help="JSON payload to identify the token to delete")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_token_by_data(data, pretty):
    """Delete a token using a data payload."""
    try:
        client = get_client()
        result = client.token.deleteToken(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@tokens.command("process-payment")
@click.option("--data", required=True, help="JSON payload for processing payment on alternate PA or PG")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def process_payment(data, pretty):
    """Process a payment on an alternate PA or PG using a token."""
    try:
        client = get_client()
        result = client.token.processPaymentOnAlternatePAorPG(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
