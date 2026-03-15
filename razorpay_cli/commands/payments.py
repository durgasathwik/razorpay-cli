import click
from razorpay_cli.utils import get_client, out, parse_json


@click.group()
def payments():
    """Manage Razorpay payments."""
    pass


@payments.command("list")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def list_payments(data, pretty):
    """Fetch all payments."""
    try:
        client = get_client()
        result = client.payment.all(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("fetch")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_payment(payment_id, pretty):
    """Fetch a single payment by ID."""
    try:
        client = get_client()
        result = client.payment.fetch(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("capture")
@click.argument("payment_id")
@click.option("--amount", required=True, type=int, help="Amount in paise.")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def capture_payment(payment_id, amount, data, pretty):
    """Capture a payment."""
    try:
        client = get_client()
        result = client.payment.capture(payment_id, amount, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("refund")
@click.argument("payment_id")
@click.option("--amount", default=None, type=int, help="Amount to refund in paise.")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def refund_payment(payment_id, amount, data, pretty):
    """Refund a payment."""
    try:
        client = get_client()
        if amount is not None:
            data = data or {}
            data["amount"] = amount
        result = client.payment.refund(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("transfer")
@click.argument("payment_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def transfer_payment(payment_id, data, pretty):
    """Create a transfer from a payment."""
    try:
        client = get_client()
        result = client.payment.transfer(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("transfers")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def list_payment_transfers(payment_id, pretty):
    """Fetch all transfers for a payment."""
    try:
        client = get_client()
        result = client.payment.transfers(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("bank-transfer")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def bank_transfer(payment_id, pretty):
    """Fetch bank transfer details for a payment."""
    try:
        client = get_client()
        result = client.payment.bank_transfer(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("upi-transfer")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def upi_transfer(payment_id, pretty):
    """Fetch UPI transfer details for a payment."""
    try:
        client = get_client()
        result = client.payment.upi_transfer(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("fetch-refunds")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_refunds(payment_id, pretty):
    """Fetch all refunds for a payment."""
    try:
        client = get_client()
        result = client.payment.fetch_multiple_refund(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("fetch-refund")
@click.argument("payment_id")
@click.option("--refund-id", required=True, help="Refund ID to fetch.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_refund(payment_id, refund_id, pretty):
    """Fetch a specific refund by ID for a payment."""
    try:
        client = get_client()
        result = client.payment.fetch_refund_id(payment_id, refund_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("edit")
@click.argument("payment_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def edit_payment(payment_id, data, pretty):
    """Edit a payment."""
    try:
        client = get_client()
        result = client.payment.edit(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("card-details")
@click.argument("payment_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def card_details(payment_id, pretty):
    """Fetch card details for a payment."""
    try:
        client = get_client()
        result = client.payment.fetchCardDetails(payment_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("downtime")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_downtime(pretty):
    """Fetch payment downtime information."""
    try:
        client = get_client()
        result = client.payment.fetchDownTime()
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("downtime-fetch")
@click.argument("downtime_id")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_downtime_by_id(downtime_id, pretty):
    """Fetch a specific payment downtime by ID."""
    try:
        client = get_client()
        result = client.payment.fetchDownTimeById(downtime_id)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("create-json")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def create_payment_json(data, pretty):
    """Create a payment using JSON payload."""
    try:
        client = get_client()
        result = client.payment.createPaymentJson(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("create-recurring")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def create_recurring(data, pretty):
    """Create a recurring payment."""
    try:
        client = get_client()
        result = client.payment.createRecurring(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("create-upi")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def create_upi(data, pretty):
    """Create a UPI payment."""
    try:
        client = get_client()
        result = client.payment.createUpi(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("validate-vpa")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def validate_vpa(data, pretty):
    """Validate a VPA (Virtual Payment Address)."""
    try:
        client = get_client()
        result = client.payment.validateVpa(data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("methods")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def fetch_payment_methods(pretty):
    """Fetch available payment methods."""
    try:
        client = get_client()
        result = client.payment.fetchPaymentMethods()
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("otp-generate")
@click.argument("payment_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def otp_generate(payment_id, data, pretty):
    """Generate OTP for a payment."""
    try:
        client = get_client()
        result = client.payment.otpGenerate(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("otp-submit")
@click.argument("payment_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def otp_submit(payment_id, data, pretty):
    """Submit OTP for a payment."""
    try:
        client = get_client()
        result = client.payment.otpSubmit(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))


@payments.command("otp-resend")
@click.argument("payment_id")
@click.option("--data", default=None, callback=parse_json, help="Extra JSON payload.")
@click.option("--pretty", is_flag=True, default=False, help="Pretty-print JSON output.")
def otp_resend(payment_id, data, pretty):
    """Resend OTP for a payment."""
    try:
        client = get_client()
        result = client.payment.otpResend(payment_id, data)
        out(result, pretty)
    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(str(e))
