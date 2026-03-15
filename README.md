# razorpay-cli

Full-featured command-line interface for the [Razorpay API](https://razorpay.com/docs/api/), built on the official [razorpay-python](https://github.com/razorpay/razorpay-python) SDK.

Covers all 26 resource groups and ~120 operations — useful for debugging billing issues, running one-off admin tasks, and scripting Razorpay workflows from the terminal.

---

## Install

```bash
git clone https://github.com/durgasathwik/razorpay-cli
cd razorpay-cli
pip install -e .
```

## Auth

Set your API credentials as environment variables:

```bash
export RAZORPAY_KEY_ID=rzp_live_xxxxxxxxxxxx
export RAZORPAY_KEY_SECRET=xxxxxxxxxxxxxxxxxxxx
```

Use `rzp_test_` keys for testing against the Razorpay sandbox.

---

## Usage

```
razorpay-cli <resource> <command> [args] [--data '{...}'] [--pretty]
```

- `--data` accepts a JSON string for request payloads
- `--pretty` pretty-prints the JSON response
- `--help` works on every command and resource group

---

## Resources & Commands

### `payment`
```bash
razorpay-cli payment list --pretty
razorpay-cli payment fetch <payment_id> --pretty
razorpay-cli payment capture <payment_id> --amount 50000
razorpay-cli payment refund <payment_id> --data '{"amount": 50000}'
razorpay-cli payment edit <payment_id> --data '{"notes": {"key": "value"}}'
razorpay-cli payment transfer <payment_id> --data '{...}'
razorpay-cli payment transfers <payment_id>
razorpay-cli payment bank-transfer <payment_id>
razorpay-cli payment upi-transfer <payment_id>
razorpay-cli payment fetch-refunds <payment_id>
razorpay-cli payment fetch-refund <payment_id> --refund-id <refund_id>
razorpay-cli payment card-details <payment_id>
razorpay-cli payment downtime
razorpay-cli payment downtime-fetch <downtime_id>
razorpay-cli payment create-json --data '{...}'
razorpay-cli payment create-recurring --data '{...}'
razorpay-cli payment create-upi --data '{...}'
razorpay-cli payment validate-vpa --data '{"value": "user@upi"}'
razorpay-cli payment methods
razorpay-cli payment otp-generate <payment_id>
razorpay-cli payment otp-submit <payment_id> --data '{"otp": "123456"}'
razorpay-cli payment otp-resend <payment_id>
```

### `order`
```bash
razorpay-cli order list --pretty
razorpay-cli order fetch <order_id>
razorpay-cli order create --data '{"amount": 50000, "currency": "INR", "receipt": "rcpt_1"}'
razorpay-cli order edit <order_id> --data '{"notes": {"key": "value"}}'
razorpay-cli order payments <order_id>
razorpay-cli order rto-review <order_id>
razorpay-cli order edit-fulfillment <order_id> --data '{...}'
```

### `refund`
```bash
razorpay-cli refund list --pretty
razorpay-cli refund fetch <refund_id>
razorpay-cli refund create --data '{"payment_id": "pay_xxx", "amount": 50000}'
razorpay-cli refund edit <refund_id> --data '{"notes": {"reason": "duplicate"}}'
```

### `customer`
```bash
razorpay-cli customer list --pretty
razorpay-cli customer fetch <customer_id>
razorpay-cli customer create --data '{"name": "Acme Corp", "email": "billing@acme.com", "contact": "9999999999"}'
razorpay-cli customer edit <customer_id> --data '{"name": "Acme Corp Updated"}'
razorpay-cli customer add-bank-account <customer_id> --data '{...}'
razorpay-cli customer delete-bank-account <customer_id> <bank_id>
razorpay-cli customer eligibility-check --data '{...}'
razorpay-cli customer fetch-eligibility <eligibility_id>
```

### `invoice`
```bash
razorpay-cli invoice list --pretty
razorpay-cli invoice fetch <invoice_id>
razorpay-cli invoice create --data '{...}'
razorpay-cli invoice edit <invoice_id> --data '{...}'
razorpay-cli invoice issue <invoice_id>
razorpay-cli invoice cancel <invoice_id>
razorpay-cli invoice delete <invoice_id>
razorpay-cli invoice notify <invoice_id> --medium email
razorpay-cli invoice notify <invoice_id> --medium sms
```

### `subscription`
```bash
razorpay-cli subscription list --pretty
razorpay-cli subscription fetch <subscription_id>
razorpay-cli subscription create --data '{...}'
razorpay-cli subscription edit <subscription_id> --data '{...}'
razorpay-cli subscription pause <subscription_id>
razorpay-cli subscription resume <subscription_id>
razorpay-cli subscription cancel <subscription_id> --data '{"cancel_at_cycle_end": 0}'
razorpay-cli subscription pending-update <subscription_id>
razorpay-cli subscription cancel-changes <subscription_id>
razorpay-cli subscription add-addon <subscription_id> --data '{...}'
razorpay-cli subscription delete-offer <subscription_id> <offer_id>
```

### `plan`
```bash
razorpay-cli plan list --pretty
razorpay-cli plan fetch <plan_id>
razorpay-cli plan create --data '{"period": "monthly", "interval": 1, "item": {"name": "Pro", "amount": 50000, "currency": "INR"}}'
```

### `token`
```bash
razorpay-cli token list <customer_id>
razorpay-cli token fetch <customer_id> <token_id>
razorpay-cli token create --data '{...}'
razorpay-cli token delete <customer_id> <token_id>
razorpay-cli token cancel <customer_id> <token_id>
razorpay-cli token fetch-token --data '{...}'
razorpay-cli token delete-token --data '{...}'
razorpay-cli token process-payment --data '{...}'
```

### `transfer`
```bash
razorpay-cli transfer list --pretty
razorpay-cli transfer fetch <transfer_id>
razorpay-cli transfer create --data '{...}'
razorpay-cli transfer edit <transfer_id> --data '{...}'
razorpay-cli transfer reverse <transfer_id> --data '{...}'
razorpay-cli transfer reversals <transfer_id>
```

### `settlement`
```bash
razorpay-cli settlement list --pretty
razorpay-cli settlement fetch <settlement_id>
razorpay-cli settlement report --data '{"year": 2026, "month": 3}'
razorpay-cli settlement create-ondemand --data '{...}'
razorpay-cli settlement list-ondemand --pretty
razorpay-cli settlement fetch-ondemand <settlement_id>
```

### `payment-link`
```bash
razorpay-cli payment-link list --pretty
razorpay-cli payment-link fetch <payment_link_id>
razorpay-cli payment-link create --data '{"amount": 50000, "currency": "INR", "description": "Pro Plan"}'
razorpay-cli payment-link edit <payment_link_id> --data '{...}'
razorpay-cli payment-link cancel <payment_link_id>
razorpay-cli payment-link notify <payment_link_id> --medium sms
```

### `virtual-account`
```bash
razorpay-cli virtual-account list --pretty
razorpay-cli virtual-account fetch <virtual_account_id>
razorpay-cli virtual-account create --data '{...}'
razorpay-cli virtual-account close <virtual_account_id>
razorpay-cli virtual-account payments <virtual_account_id>
razorpay-cli virtual-account add-receiver <virtual_account_id> --data '{...}'
razorpay-cli virtual-account add-payer <virtual_account_id> --data '{...}'
razorpay-cli virtual-account delete-payer <virtual_account_id> <allowed_player_id>
```

### `qr-code`
```bash
razorpay-cli qr-code list --pretty
razorpay-cli qr-code fetch <qrcode_id>
razorpay-cli qr-code create --data '{...}'
razorpay-cli qr-code close <qrcode_id>
razorpay-cli qr-code payments <qrcode_id>
```

### `dispute`
```bash
razorpay-cli dispute list --pretty
razorpay-cli dispute fetch <dispute_id>
razorpay-cli dispute accept <dispute_id>
razorpay-cli dispute contest <dispute_id> --data '{...}'
```

### `webhook`
```bash
razorpay-cli webhook list --account-id <account_id>
razorpay-cli webhook create --data '{...}' --account-id <account_id>
razorpay-cli webhook fetch <webhook_id> --account-id <account_id>
razorpay-cli webhook edit <webhook_id> --account-id <account_id> --data '{...}'
razorpay-cli webhook delete <webhook_id> --account-id <account_id>
```

### `account`
```bash
razorpay-cli account create --data '{...}'
razorpay-cli account fetch <account_id>
razorpay-cli account edit <account_id> --data '{...}'
razorpay-cli account delete <account_id>
razorpay-cli account upload-doc <account_id> --data '{...}'
razorpay-cli account fetch-doc <account_id>
```

### `stakeholder`
```bash
razorpay-cli stakeholder list <account_id>
razorpay-cli stakeholder create <account_id> --data '{...}'
razorpay-cli stakeholder fetch <account_id> <stakeholder_id>
razorpay-cli stakeholder edit <account_id> <stakeholder_id> --data '{...}'
razorpay-cli stakeholder upload-doc <account_id> <stakeholder_id> --data '{...}'
razorpay-cli stakeholder fetch-doc <account_id> <stakeholder_id>
```

### `product`
```bash
razorpay-cli product request-config <account_id> --data '{...}'
razorpay-cli product fetch <account_id> <product_id>
razorpay-cli product edit <account_id> <product_id> --data '{...}'
razorpay-cli product fetch-tnc <product_name>
```

### `document`
```bash
razorpay-cli document create --data '{...}'
razorpay-cli document fetch <dispute_id>
```

### `card`
```bash
razorpay-cli card fetch <card_id>
razorpay-cli card request-reference --data '{...}'
```

### `item`
```bash
razorpay-cli item list --pretty
razorpay-cli item fetch <item_id>
razorpay-cli item create --data '{"name": "Pro Plan", "amount": 50000, "currency": "INR"}'
razorpay-cli item edit <item_id> --data '{...}'
razorpay-cli item delete <item_id>
```

### `addon`
```bash
razorpay-cli addon list --pretty
razorpay-cli addon fetch <addon_id>
razorpay-cli addon delete <addon_id>
```

### `fund-account`
```bash
razorpay-cli fund-account list --pretty
razorpay-cli fund-account create --data '{"customer_id": "cust_xxx", "account_type": "bank_account", "bank_account": {...}}'
```

### `iin`
```bash
razorpay-cli iin fetch <token_iin>
razorpay-cli iin list --pretty
```

### `registration-link`
```bash
razorpay-cli registration-link create --data '{...}'
```

### `device-activity`
```bash
razorpay-cli device-activity create --data '{...}' --device-mode wired
razorpay-cli device-activity status <activity_id> --device-mode wireless
```

---

## Requirements

- Python 3.8+
- `razorpay >= 1.4.0`
- `click >= 8.0.0`

---

## License

MIT
