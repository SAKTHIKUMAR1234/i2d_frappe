# I2D Frappe

ERPNext adapter for I2D (Image to Data).

## What I2D is

I2D turns photos and scans of business documents (bills, invoices, delivery
challans, receipts) into verified ERP entries:

1. The user scans a document in the mobile app.
2. The app sends the image to the I2D core service.
3. The core extracts the data, maps it to the target ERP, and asks the user to
   verify it.
4. The core creates the entry in the ERP through an adapter.

## How the repositories fit

| Repository   | Role |
|--------------|------|
| `i2d-app`    | Flutter app. Scans documents, sends them to the core, and shows the extracted data for review. |
| `i2d-core`   | Go service. Extracts data, keeps the verification state, and calls the ERP adapters. Holds no ERP-specific logic beyond the adapter interface. |
| `i2d_frappe` | This repository. A Frappe app installed on the ERPNext site. It exposes whitelisted endpoints that `i2d-core` calls, and holds the DocTypes for mapping and verification. |

```
i2d-app (Flutter) --> i2d-core (Go) --> i2d_frappe (Frappe app) --> ERPNext
```

## Current state

This is a skeleton:

- `I2D Settings` (Single DocType, System Manager only): I2D core URL, the name
  of the site-config/environment key that holds the core API key (never the
  key itself), and an enabled flag.
- `i2d_frappe.api.ping`: a System Manager-only health check that returns the
  app name, version and site.

## Install on a bench

The app needs ERPNext on Frappe version-16.

With bench:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app git@github.com:SAKTHIKUMAR1234/i2d_frappe.git --branch main
bench --site $SITE install-app i2d_frappe
bench --site $SITE migrate
```

With pilot:

```bash
./bin/pilot -b $BENCH get-app git@github.com:SAKTHIKUMAR1234/i2d_frappe.git --branch main
./bin/pilot -b $BENCH install-app $SITE i2d_frappe
./bin/pilot -b $BENCH frappe --site $SITE migrate
```

Check the install with an API key/secret of a System Manager user:

```bash
curl -H "Authorization: token $API_KEY:$API_SECRET" \
  http://$SITE:$PORT/api/method/i2d_frappe.api.ping
```

## Tests

```bash
bench --site $SITE set-config allow_tests true
bench --site $SITE run-tests --app i2d_frappe
```

## Contributing

This app uses `pre-commit` for formatting and linting:

```bash
cd apps/i2d_frappe
pre-commit install
```

## License

MIT
