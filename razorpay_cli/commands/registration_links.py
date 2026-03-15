import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group("registration-links")
def registration_links():
    """Manage Razorpay registration links."""
    pass


@registration_links.command("create")
@data_option
@pretty_option
def create_registration_link(data, pretty):
    """Create a new registration link."""
    try:
        client = get_client()
        result = client.registration_link.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
