import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def plans():
    """Manage Razorpay plans."""
    pass


@plans.command("list")
@click.option("--data", default="{}", help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_plans(data, pretty):
    """List all plans."""
    try:
        client = get_client()
        result = client.plan.all(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@plans.command("fetch")
@click.argument("plan_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_plan(plan_id, pretty):
    """Fetch a plan by ID."""
    try:
        client = get_client()
        result = client.plan.fetch(plan_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@plans.command("create")
@click.option("--data", required=True, help="JSON payload for plan creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_plan(data, pretty):
    """Create a new plan."""
    try:
        client = get_client()
        result = client.plan.create(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
