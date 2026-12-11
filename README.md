# dailydealsgb — eBay Business Dashboard

A professional dashboard for running the eBay UK business **dailydealsgb** (owner: Bilawal Khan Jadoon) from one place — on a phone or a laptop, from anywhere, free of cost.

The live dashboard is a fullstack web app hosted on its own link. It is responsive, so it works on a phone (add it to the home screen for app-like use) and on a laptop, and it keeps updating even when the laptop is off. This repository holds the project's source, documentation and eBay API integration code, so the project is backed up and portable. The live dashboard app itself is not exported from its host — this repo is the project's home for everything that can live in source control.

## What the system does

- **Notification Center** — new orders, offers waiting, unread messages and recent seller reviews, in one place. Automatic checks every 30 minutes; a manual "Check now" on demand.
- **All Listings** — every live listing with price, cost, estimated profit, stock, sold count and views. Views are only ever shown from a real read, never estimated.
- **Profit Calculator** — both directions: enter a price and see the profit, or enter a target profit and see the required price. Uses the real eBay label prices recorded in `docs/pricing.md`.
- **Compare Prices** — our listing against partner and rival listings: price, free/paid delivery, buyer total, and a cheaper/dearer verdict.
- **Partner Stock Watch** — five partner eBay links checked four times a day; alerts only when a partner listing ends, then nags every 5 minutes until acknowledged.
- **Dropship Tracking** — per-product sections showing source cost, our price, eBay fee and profit, with stock watches on the source listings.
- **Stock Alerts** — red alerts when a listed product's stock finishes ("khatm ho gayi hai, hata do"), yellow warnings when stock is low.
- **Add New Product** — upload up to 12 pictures, enter cost price and target profit, choose Free postage or Buyer pays. The listing price is worked out live, including eBay fees. Nothing goes on eBay until the owner taps **Approve & list** and confirms — then the listing is created exactly as approved and joins dashboard tracking.

## Live listings (as of 11 Dec 2026)

| Product | Item | Price | Qty |
| --- | --- | --- | --- |
| BT Hybrid Connect | 227653357857 | £9.00 | 3 |
| EE Smart WiFi Extender 7 Plus | 227653390700 | £107.00 | 3 |
| BT/EE TV Pro 4K | 227653402348 | £136.00 | 3 |
| BT Smart Hub 3 | 227654144149 | £50.50 | 3 |
| BT Complete Wi-Fi Disc | 227654213925 | £64.50 | 1 |
| Wolf Refuse Sacks — Pack of 1 (variation) | 227656433755 | £9.35 FREE | 10 |
| Wolf Refuse Sacks — Pack of 2 (variation) | 227656433755 | £13.36 FREE | 5 |
| Wolf Refuse Sacks — old 1-pack | 227656376458 | £6.50 | 10 |
| Wolf Refuse Sacks — old 2-pack | 227656369771 | £16.99 FREE | 5 |
| FRAGILE Tape — 6/12/18 rolls (variation) | 227656513635 | £6.34 / £11.63 / £16.79 | 1 each |
| FRAGILE Tape — 6-pack | 227656521496 | £10.15 FREE | 1 |
| Christmas Toilet Seat Set (dropship) | 227657329297 | £10.72 FREE | Santa 3 / Snowman 3 |
| Strip Blind (dropship) | 227657388358 | £10.65 FREE | 3 |

## How to use it

1. Open the dashboard link on any phone or laptop.
2. Check the **Notification Center** for new orders, offers and messages.
3. To add a product: **Add New Product** → upload pictures → enter cost price and target profit → choose Free postage or Buyer pays → check the live price breakdown → **Approve & list** to confirm.
4. Act on red stock alerts: when a product's stock finishes, remove the listing.
5. The dashboard checks itself every 30 minutes; use **Check now** for an immediate refresh.

## eBay API status

The dashboard currently reads eBay data through periodic checks. The fast version — live data in seconds via the eBay API — is being connected:

- eBay Developers account **dailygb** registered 11 Dec 2026; eBay is reviewing it. Approval needs at least one business day, expected **Monday 14 Dec 2026**.
- Until approval, no Production keyset (App ID / Cert ID / RuName) can be created and no API connection is possible.
- After approval: create the Production keyset, set up the RuName, complete OAuth consent (read-only), then the first live API check runs and the Notification Center moves to API data.
- Full plan: `docs/ebay-api-plan.md`. Verified connect parameters: `docs/ebay-api-plan.md` (endpoints, scopes, RuName gotchas, token lifetimes).

## Safety rules

- Dashboard data is **read-only**. No listing is created, revised or ended, and no message is sent, without the owner's explicit approval of the exact action and details.
- Listings are written in professional English only, and describe the item exactly as it is.
- Postage is paid by the buyer (and return postage by the buyer) unless the owner says otherwise for a particular product.
- Never offer Special Delivery or another expensive service at a flat cheap price or free — the buyer selecting it could force a ~£9–10+ label.
- Never invent sold counts, per-pack sales splits or view figures that eBay does not show.

## Repository structure

```
dailydealsgb-dashboard/
├── README.md                 # This file
├── LICENSE                   # MIT
├── .gitignore
├── docs/
│   ├── system-spec.md        # Dashboard sections, workflows and safety rules
│   ├── ebay-api-plan.md      # eBay API integration plan (OAuth, endpoints, Monday steps)
│   └── pricing.md            # Verified fees, pricing formulas and label prices
└── ebay-api/
    └── helpers.py            # Read-only eBay API helpers (orders, user) via the connector
```

## Secrets

No secret, token, password, App ID, Cert ID or RuName value is stored anywhere in this repository. API credentials live in the secure connector only and are never written to a file.

## License

MIT — see `LICENSE`.
