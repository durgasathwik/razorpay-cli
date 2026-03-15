import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def customers():
    """Manage Razorpay customers."""
    pass


@customers.command("list")
@click.option("--data", default="{}", help="JSON filters (e.g. '{\"count\":10}')")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def list_customers(data, pretty):
    """List all customers."""
    try:
        client = get_client()
        result = client.customer.all(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("fetch")
@click.argument("customer_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_customer(customer_id, pretty):
    """Fetch a customer by ID."""
    try:
        client = get_client()
        result = client.customer.fetch(customer_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("create")
@click.option("--data", required=True, help="JSON payload for customer creation")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def create_customer(data, pretty):
    """Create a new customer."""
    try:
        client = get_client()
        result = client.customer.create(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("edit")
@click.argument("customer_id")
@click.option("--data", required=True, help="JSON payload with fields to update")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def edit_customer(customer_id, data, pretty):
    """Edit an existing customer."""
    try:
        client = get_client()
        result = client.customer.edit(customer_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("add-bank-account")
@click.argument("customer_id")
@click.option("--data", required=True, help="JSON payload for bank account")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def add_bank_account(customer_id, data, pretty):
    """Add a bank account to a customer."""
    try:
        client = get_client()
        result = client.customer.addBankAccount(customer_id, parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("delete-bank-account")
@click.argument("customer_id")
@click.argument("bank_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def delete_bank_account(customer_id, bank_id, pretty):
    """Delete a bank account from a customer."""
    try:
        client = get_client()
        result = client.customer.deleteBankAccount(customer_id, bank_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("eligibility-check")
@click.option("--data", required=True, help="JSON payload for eligibility check request")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def eligibility_check(data, pretty):
    """Request an eligibility check for a customer."""
    try:
        client = get_client()
        result = client.customer.requestEligibilityCheck(parse_json(data))
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))


@customers.command("fetch-eligibility")
@click.argument("eligibility_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output")
def fetch_eligibility(eligibility_id, pretty):
    """Fetch eligibility check result by ID."""
    try:
        client = get_client()
        result = client.customer.fetchEligibility(eligibility_id)
        out(result, pretty)
    except Exception as e:
        raise click.ClickException(str(e))
