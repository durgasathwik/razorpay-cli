import click

from razorpay_cli.commands.payments import payments
from razorpay_cli.commands.orders import orders
from razorpay_cli.commands.refunds import refunds
from razorpay_cli.commands.customers import customers
from razorpay_cli.commands.invoices import invoices
from razorpay_cli.commands.subscriptions import subscriptions
from razorpay_cli.commands.plans import plans
from razorpay_cli.commands.tokens import tokens
from razorpay_cli.commands.transfers import transfers
from razorpay_cli.commands.settlements import settlements
from razorpay_cli.commands.payment_links import payment_links
from razorpay_cli.commands.virtual_accounts import virtual_accounts
from razorpay_cli.commands.qr_codes import qr_codes
from razorpay_cli.commands.disputes import disputes
from razorpay_cli.commands.webhooks import webhooks
from razorpay_cli.commands.accounts import accounts
from razorpay_cli.commands.stakeholders import stakeholders
from razorpay_cli.commands.documents import documents
from razorpay_cli.commands.products import products
from razorpay_cli.commands.cards import cards
from razorpay_cli.commands.items import items
from razorpay_cli.commands.addons import addons
from razorpay_cli.commands.fund_accounts import fund_accounts
from razorpay_cli.commands.iins import iins
from razorpay_cli.commands.registration_links import registration_links
from razorpay_cli.commands.device_activities import device_activities


@click.group()
def cli():
    """Razorpay CLI — full API access via the command line.

    Auth: set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET environment variables.

    \b
    Examples:
      razorpay-cli payment list --pretty
      razorpay-cli order create --data '{"amount":50000,"currency":"INR","receipt":"rcpt_1"}'
      razorpay-cli customer fetch cust_123 --pretty
      razorpay-cli invoice issue inv_456
    """
    pass


cli.add_command(payments, "payment")
cli.add_command(orders, "order")
cli.add_command(refunds, "refund")
cli.add_command(customers, "customer")
cli.add_command(invoices, "invoice")
cli.add_command(subscriptions, "subscription")
cli.add_command(plans, "plan")
cli.add_command(tokens, "token")
cli.add_command(transfers, "transfer")
cli.add_command(settlements, "settlement")
cli.add_command(payment_links, "payment-link")
cli.add_command(virtual_accounts, "virtual-account")
cli.add_command(qr_codes, "qr-code")
cli.add_command(disputes, "dispute")
cli.add_command(webhooks, "webhook")
cli.add_command(accounts, "account")
cli.add_command(stakeholders, "stakeholder")
cli.add_command(documents, "document")
cli.add_command(products, "product")
cli.add_command(cards, "card")
cli.add_command(items, "item")
cli.add_command(addons, "addon")
cli.add_command(fund_accounts, "fund-account")
cli.add_command(iins, "iin")
cli.add_command(registration_links, "registration-link")
cli.add_command(device_activities, "device-activity")


if __name__ == "__main__":
    cli()
