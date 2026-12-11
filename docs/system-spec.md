# System specification — dailydealsgb eBay dashboard

Professional, company-style dashboard for managing the eBay UK business **dailydealsgb** (owner: Bilawal Khan Jadoon) from one place. English UI. Responsive: two-column layout on a laptop, stacked on a phone; add to the phone home screen for app-like use.

## Sections

### Home / Overview
Grouped menu: **Manage your eBay**, **Pricing**, **Stock & alerts**. Live stats (listings count, profit in stock, sold), a Check Now button, an alerts bell, and a product strip.

### Notification Center
Three groups, plus a fourth added in the professional rebuild:

- **New Orders** — orders awaiting dispatch, from the Fulfillment API once connected (browser check until then).
- **Offers** — Best Offers waiting on the owner's listings.
- **Messages** — unread buyer messages / conversations.
- **Reviews** — recent seller feedback.

Each group shows its count and an honest empty state when there is nothing new. A "Last updated" timestamp is shown at the bottom. The manual "Check now" reads only the three list pages (orders, offers, messages); listing view counts refresh only in the automatic 30-minute background check. If the signed-in session is unavailable, the check stops immediately instead of hunting for a session, and the last known data stays visible.

### All Listings
Table of every live listing: name, item number, cost, selling price, estimated profit, stock, sold, views. Views are only ever shown from a real read, never estimated. As of 11 Dec 2026 there are 12 live listings (5 networking, 3 Wolf bin-bag listings, 2 Fragile Tape listings, 2 Divya dropship listings) — see `README.md` for the list.

### Profit Calculator
Two directions, with pack options and real label prices:

- **Enter price, see profit** — type a selling price, choose a pack and buyer-pays or free postage, get the full breakdown (price, pack, cost, postage charged, label, fees, profit, profit per pack).
- **Enter target profit, see price** — type a target profit and get the required selling price.

Formulas and label prices: `docs/pricing.md`.

### Compare Prices
Each of our listings against its partner listing and real rival listings: price, free/paid delivery, buyer total, and a cheaper/dearer verdict. Rival prices refresh in the background on their own schedule, with a "Refresh rivals" button. A partner postage field is shown as "—" when unknown, never guessed.

### Partner Stock Watch
Five partner eBay links, checked four times a day. Notify **only** when a partner listing has ended, then nag every 5 minutes until the owner replies OK.

| Partner product | Partner item | Own item |
| --- | --- | --- |
| BT Hybrid Connect | 115752149897 | 227653357857 |
| EE Smart WiFi Extender 7 Plus | 116974812232 | 227653390700 |
| BT/EE TV Pro 4K | 116146808035 | 227653402348 |
| BT Smart Hub 3 | 117456413056 | 227654144149 |
| BT Complete Wi-Fi Disc | 116270502078 | 227654213925 |

### Dropship Tracking
One section per dropship product, showing source cost, our price, eBay fee and profit:

- **Christmas Toilet Seat Set** — source Divya item 285596059432, £7.05; our price £10.72 FREE postage; fee £1.67; profit £2.00. Royal Mail Tracked 48, last Christmas posting Sat 19 Dec 2026.
- **Strip Blind** — source vicky_hemdev item 143636060778, £6.99 FREE; our price £10.65 FREE; fee £1.67; profit £2.00. Colour is random on the source and mirrored in our listing.

Divya Enterprises (accounts `divchi` and `vicky_hemdev`, same person) ships free direct to the customer and sends nothing in the parcel. The workflow: buy from Divya at checkout with the customer address, then enter Divya's tracking number only — no own label. Listings use the owner's own images only, never Divya photos.

### Stock Alerts
- **Red alert** when a listed product's stock finishes: "khatm ho gayi hai, hata do" — remove it from the account.
- **Yellow warning** when stock is low (for example a partner with 1 left, or a source at 5 or fewer).
- **Dropship source watches**: the Divya source item is checked twice daily (~09:00 and ~20:00); alert + nag every 5 minutes as soon as stock is 5 or fewer or a design ends, until the owner replies OK.

Known stock risks (recorded 11 Dec 2026, owner aware): the two Tape listings display 42 rolls against 36 actually held — adjust the other listing's quantity as soon as one sells. The three Wolf listings display 40 rolls against 20 actually held — the owner said to leave quantities as they are.

### Add New Product
The workflow for listing a new product:

1. Owner uploads up to 12 pictures of the product.
2. Owner enters **cost price** and **target profit**.
3. Owner chooses **Free postage** or **Buyer pays**.
4. The listing price is worked out live, including eBay fees, and shown with a full breakdown.
5. The request is saved as a card with **Approve & list** / **Delete**.
6. Nothing goes on eBay until the owner taps **Approve & list** and confirms. The listing is then created exactly as approved and joins dashboard tracking.

The owner also fills in whatever other options the listing needs (title, condition, specifics, postage services); the dashboard asks for them in the form.

### Alerts & History
Alerts screen with notification cards (partner ended, last piece, stock finished). History keeps a record of checks and changes.

## Workflows

### Daily check
Open the dashboard → Notification Center shows new orders, offers, messages and reviews → act on anything new → check red stock alerts.

### New order
A new order appears in the Notification Center. Dispatch: for own stock, buy the cheapest suitable label at dispatch in eBay's label flow and enter tracking; for dropship, buy from Divya with the customer address and enter Divya's tracking only. Buyer name and address are visible in Seller Hub without buying a label.

### New product
Use **Add New Product** (above). The owner supplies pictures, cost price and target profit; the dashboard works out the price; the owner approves; the listing is created exactly as approved.

## Safety rules

- **Read-only data.** The dashboard reads eBay data; it does not change anything on eBay by itself.
- **No listing, revision, ending or message without the owner's explicit approval** of the exact action and details. An ambiguous "yes" is not a go-ahead.
- **Listings are in professional English only** — never any other language in a listing, even though the owner chats in Roman Urdu. Titles and descriptions describe the item exactly as it is, with nothing false.
- **Postage is paid by the buyer, and return postage by the buyer**, unless the owner specifically says otherwise for a particular product. Offer multiple postage services per listing (up to eBay's limit).
- **Never offer Special Delivery or another expensive service at a flat cheap price or free** — a buyer selecting it could force a ~£9–10+ label. With free postage, offer only cheaper services; with buyer-pays, price each service at its real cost or do not offer it. If the buyer paid for a fast service, use it.
- **Never invent** sold counts, per-pack sales splits or view figures that eBay does not show. If a figure is unavailable, say so.
- **Dropshipping note:** eBay policy allows dropshipping only from wholesale suppliers under contract, not from another retailer/marketplace. The Divya model proceeds on the owner's decision (blind parcel, own images only).
- **Promoted Listings:** blocked on dailydealsgb as of 10 Dec 2026 despite an "unlocked" email; set a 5% campaign only once the account is actually eligible.
- **Click & Collect** stays enrolled — do not disable without the owner's permission.

## Data sources (until the API connects)

- Listing pages and Seller Hub, read through periodic checks (every 30 minutes) and manual "Check now".
- Live data will move to the eBay API once the developer account is approved — see `docs/ebay-api-plan.md`.
