import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def stakeholders():
    """Manage Razorpay stakeholders."""
    pass


@stakeholders.command("list")
@click.argument("account_id")
@click.option("--data", default=None, callback=parse_json, help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_stakeholders(account_id, data, pretty):
    """List all stakeholders for an account."""
    try:
        client = get_client()
        result = client.stakeholder.all(account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@stakeholders.command("create")
@click.argument("account_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for stakeholder creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_stakeholder(account_id, data, pretty):
    """Create a new stakeholder for an account."""
    try:
        client = get_client()
        result = client.stakeholder.create(account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@stakeholders.command("fetch")
@click.argument("account_id")
@click.argument("stakeholder_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_stakeholder(account_id, stakeholder_id, pretty):
    """Fetch a stakeholder by ID."""
    try:
        client = get_client()
        result = client.stakeholder.fetch(account_id, stakeholder_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@stakeholders.command("edit")
@click.argument("account_id")
@click.argument("stakeholder_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_stakeholder(account_id, stakeholder_id, data, pretty):
    """Edit an existing stakeholder."""
    try:
        client = get_client()
        result = client.stakeholder.edit(account_id, stakeholder_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@stakeholders.command("upload-doc")
@click.argument("account_id")
@click.argument("stakeholder_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for document upload")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def upload_stakeholder_doc(account_id, stakeholder_id, data, pretty):
    """Upload a document for a stakeholder."""
    try:
        client = get_client()
        result = client.stakeholder.uploadStakeholderDoc(account_id, stakeholder_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@stakeholders.command("fetch-doc")
@click.argument("account_id")
@click.argument("stakeholder_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_stakeholder_doc(account_id, stakeholder_id, pretty):
    """Fetch documents for a stakeholder."""
    try:
        client = get_client()
        result = client.stakeholder.fetchStakeholderDoc(account_id, stakeholder_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
