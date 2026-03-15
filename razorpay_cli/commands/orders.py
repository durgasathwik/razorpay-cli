import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def orders():
    """Manage Razorpay orders."""
    pass


@orders.command("list")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def list_orders(data, pretty):
    """Fetch all orders."""
    try:
        client = get_client()
        result = client.order.all(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("fetch")
@click.argument("order_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_order(order_id, pretty):
    """Fetch a single order by ID."""
    try:
        client = get_client()
        result = client.order.fetch(order_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("create")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def create_order(data, pretty):
    """Create a new order."""
    try:
        client = get_client()
        result = client.order.create(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("edit")
@click.argument("order_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def edit_order(order_id, data, pretty):
    """Edit an existing order."""
    try:
        client = get_client()
        result = client.order.edit(order_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("payments")
@click.argument("order_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def order_payments(order_id, pretty):
    """Fetch all payments for an order."""
    try:
        client = get_client()
        result = client.order.payments(order_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("rto-review")
@click.argument("order_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def rto_review(order_id, pretty):
    """View RTO review for an order."""
    try:
        client = get_client()
        result = client.order.viewRtoReview(order_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@orders.command("edit-fulfillment")
@click.argument("order_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def edit_fulfillment(order_id, data, pretty):
    """Edit fulfillment details for an order."""
    try:
        client = get_client()
        result = client.order.editFulfillment(order_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))
