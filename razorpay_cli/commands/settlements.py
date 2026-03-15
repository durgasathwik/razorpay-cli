import click

from razorpay_cli.utils import get_client, out, parse_json, pretty_option, data_option


@click.group()
def settlements():
    """Manage Razorpay settlements."""
    pass


@settlements.command("list")
@data_option
@pretty_option
def list_settlements(data, pretty):
    """List all settlements."""
    try:
        client = get_client()
        result = client.settlement.all(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@settlements.command("fetch")
@click.argument("settlement_id")
@pretty_option
def fetch_settlement(settlement_id, pretty):
    """Fetch a settlement by ID."""
    try:
        client = get_client()
        result = client.settlement.fetch(settlement_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@settlements.command("report")
@data_option
@pretty_option
def settlement_report(data, pretty):
    """Fetch settlement report."""
    try:
        client = get_client()
        result = client.settlement.report(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@settlements.command("create-ondemand")
@data_option
@pretty_option
def create_ondemand(data, pretty):
    """Create an on-demand settlement."""
    try:
        client = get_client()
        result = client.settlement.create_ondemand_settlement(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@settlements.command("list-ondemand")
@data_option
@pretty_option
def list_ondemand(data, pretty):
    """List all on-demand settlements."""
    try:
        client = get_client()
        result = client.settlement.fetch_all_ondemand_settlement(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@settlements.command("fetch-ondemand")
@click.argument("settlement_id")
@pretty_option
def fetch_ondemand(settlement_id, pretty):
    """Fetch an on-demand settlement by ID."""
    try:
        client = get_client()
        result = client.settlement.fetch_ondemand_settlement_id(settlement_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
