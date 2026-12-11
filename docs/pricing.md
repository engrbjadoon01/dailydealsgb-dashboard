# Pricing — verified fees, formulas and label prices

All figures below are recorded from live checks on the dailydealsgb account. Nothing here is guessed. Where a formula is derived from the recorded fee structure rather than quoted verbatim, that is stated.

## eBay fees (recorded)

- **Final value fee: 12.8%** of the total buyer payment (price + postage charged, for buyer-pays listings).
- **Per-order fee: £0.30.**
- **Listing fee: £0.36** per listing.
- **Profit definition:** profit = price + postage received − cost − fees − label.

Verify the current fees before reusing them for a new category.

## Pricing formulas

### Dropship, £2.00 profit (recorded verbatim, verified in Python 11 Dec 2026)

```
price = (cost + £0.30 + £2.00) / 0.872
```

Applies where the source ships free to the customer (Divya source delivery is free), so there is no label cost for us. Every price in the Divya top-10 list was re-checked with this formula and gives exactly £2.00 profit.

### General formulas (derived from the recorded fee structure above)

Buyer-pays postage — assumes the label bought at dispatch costs the same as the postage charged to the buyer (true for the standard services below when the cheapest label is used):

```
required price = (cost + target profit + £0.30 + £0.36 + 0.128 × postage charged) / 0.872
```

Free postage — the seller pays the label:

```
required price = (cost + target profit + label + £0.66) / 0.872
```

(£0.66 = £0.30 per-order fee + £0.36 listing fee; 0.872 = 1 − 0.128.)

## Standard buyer-paid postage set (recorded)

- Evri Tracked Drop-off **£2.99**
- Royal Mail Tracked 48 **£3.75**
- InPost Store to Door **£2.99**

## eBay label prices — live check 10 Dec 2026, dailydealsgb, mainland UK

Size limits: **Small** max 45 × 35 × 16 cm; **Medium** max 61 × 46 × 46 cm. Compensation: Evri / InPost up to £25, Royal Mail up to £75.

| Service | Up to 1 kg | 1–2 kg |
| --- | --- | --- |
| Evri Standard Drop-off | £3.22 | £4.25 |
| InPost Shops Drop-off (cheapest up to 2 kg) | £2.69 | £3.71 |
| Royal Mail Tracked 48 — Small | £2.90 | £3.75 |
| Royal Mail Tracked 48 — Medium | £5.70 | £5.70 |

2–5 kg (Medium): Evri Standard Drop-off £6.02, InPost Shops £5.21, Royal Mail Tracked 48 £7.55.

Heavy packs (Evri's own prices, inc. VAT, checked 10 Dec 2026): 10 rolls ≈ 10.5–11 kg → 10–15 kg band, home £10.28 / ParcelShop £9.01; 5–10 kg £6.68 home / £5.87 ParcelShop; up to 5 kg ParcelShop £2.62. Royal Mail Tracked 48 max 2 kg — it cannot ship a full box.

## Worked examples (recorded)

### Dropship, £2.00 profit each
- Christmas Toilet Seat Set: £10.72 − £7.05 (Divya cost) − £1.67 (fee) = **£2.00**.
- Strip Blind: £10.65 − £6.99 (source cost) − £1.67 (fee) = **£2.00**.

### Divya top 10 (cost → our price, £2.00 profit each)
Strip blind £6.99 → £10.65; Trellis £8.99 → £12.95; Coco bricks (vicky) £5.99 → £9.51; Hanging baskets £6.99 → £10.65; Triangle shelf £13.29 → £17.88; Heater £23.01 → £29.03; Coco bricks (divchi) £6.05 → £9.58; Potty ladder £10.05 → £14.16; Ride-on suitcase £30.05 → £37.10; Grow tunnel £23.15 → £29.19.

### Fragile Tape (buyer-pays, total profit £12 if all 36 rolls sell)
- 6 rolls £6.34 + £2.90 postage = £9.24 (profit £2.00)
- 12 rolls £11.63 + £3.75 = £15.38 (profit £4.00)
- 18 rolls £16.79 + £3.75 = £20.54 (profit £6.00)

Tape 6-pack, free postage: £10.15, profit £3.00 (priced on an InPost £2.69 label, assuming the 6-roll pack is ~1 kg; £11.32 if it is over 1 kg).

### Wolf bin bags (free postage)
- Pack of 1, £9.35: profit **£2.28** (dashboard-verified).
- Pack of 2, £13.36: label £3.71 → profit £4.28; label £5.21 → £2.78; label £7.55 (RM) → £0.44. The £5.00 target is **not** met if 2 rolls weigh over 2 kg.

### EE Extender
£107.00 with Evri £2.99 postage → profit **~£7.26** (fee is 12.8% on price + postage). Break-even ~£98.67. The partner's £94.99 would be a ~£3.21 loss for us — do not match it.

### Bin Bags calculator (verified 10 Dec 2026)
1 pack at £7.99, buyer-pays Evri £2.99 → profit £4.42. Same price with free postage → profit £1.82.

## Postage rules (recorded)

- Postage is paid by the buyer, and return postage by the buyer, unless the owner says otherwise for a particular product.
- Offer **multiple** postage services per listing (up to eBay's limit); the buyer chooses at checkout.
- **Never offer Special Delivery (or another expensive service) at a flat £2.99/£3.75 or free** — a buyer selecting it could force a ~£9–10+ label. With free postage, offer only cheaper services; with buyer-pays, price each service at its real cost or do not offer it. If the buyer paid for a fast service, use it.
- At dispatch, buy the **cheapest suitable label** in eBay's label flow.
- "InPost Locker to Door" is not in eBay's additional-services list (available: InPost Store to Door, Inpost Locker Drop-off, InPost 48, InPost 24).

## Caveats (recorded, unresolved)

- **Roll weight is unverified.** Wolf roll ~1.1–1.2 kg (estimate); Fragile Tape 6-roll pack ~1 kg (assumption). Weigh one roll before relying on a label band.
- The dashboard's free-postage calculator still uses a flat £2.99 label for every pack size — wrong for heavier packs and full boxes. A weight-based fix was offered to the owner on 10 Dec 2026 and is awaiting his decision.
- Never invent sold counts, per-pack sales splits or view figures that eBay does not show.
- The £5.00 profit target on the Wolf Pack of 2 assumes a £2.99 label; real labels cost more (see the worked example above).
