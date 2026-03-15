import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def accounts():
    """Manage Razorpay accounts."""
    pass


@accounts.command("create")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for account creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_account(data, pretty):
    """Create a new account."""
    try:
        client = get_client()
        result = client.account.create(data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@accounts.command("fetch")
@click.argument("account_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_account(account_id, pretty):
    """Fetch an account by ID."""
    try:
        client = get_client()
        result = client.account.fetch(account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@accounts.command("edit")
@click.argument("account_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_account(account_id, data, pretty):
    """Edit an existing account."""
    try:
        client = get_client()
        result = client.account.edit(account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@accounts.command("delete")
@click.argument("account_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_account(account_id, pretty):
    """Delete an account."""
    try:
        client = get_client()
        result = client.account.delete(account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@accounts.command("upload-doc")
@click.argument("account_id")
@click.option("--data", required=True, callback=parse_json, help="JSON payload for document upload")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def upload_account_doc(account_id, data, pretty):
    """Upload a document for an account."""
    try:
        client = get_client()
        result = client.account.uploadAccountDoc(account_id, data)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@accounts.command("fetch-doc")
@click.argument("account_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_account_doc(account_id, pretty):
    """Fetch documents for an account."""
    try:
        client = get_client()
        result = client.account.fetchAccountDoc(account_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
