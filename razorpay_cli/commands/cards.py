import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def cards():
    """Manage Razorpay cards."""
    pass


@cards.command("fetch")
@click.argument("card_id")
@pretty_option
def fetch_card(card_id, pretty):
    """Fetch a card by ID."""
    try:
        client = get_client()
        result = client.card.fetch(card_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@cards.command("request-reference")
@data_option
@pretty_option
def request_card_reference(data, pretty):
    """Request a card reference."""
    try:
        client = get_client()
        result = client.card.requestCardReference(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
