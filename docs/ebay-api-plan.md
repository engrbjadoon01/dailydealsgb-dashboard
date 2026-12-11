# eBay API integration plan — dailydealsgb

## Goal

Replace the slow browser-based Notification Center check with direct eBay API data. The browser check took **85+ seconds and never completed** (user screenshot 11 Dec 2026, 13:44 GMT). The user requires orders, offers and messages **within seconds, max one minute**. The API returns them in seconds — no browser, no signed-in Chrome needed.

## APIs used

### Orders — Fulfillment API (Sell)
- `GET https://api.ebay.com/sell/fulfillment/v1/order`
- Returns orders from the last 90 days by default. Use the `lastmodifieddate` filter for incremental sync.
- Required scope (verified): `https://api.ebay.com/oauth/api_scope/sell.fulfillment.readonly`

### Messages — Message API (Commerce)
- `GET https://api.ebay.com/commerce/message/v1/conversation`
- `conversation_type` query parameter is required (`FROM_MEMBERS` for buyer messages, `FROM_EBAY` for eBay messages). Filter by `conversation_status=UNREAD` for unread messages.
- Scope: **not yet verified** — confirm the exact scope string from eBay's developer docs at build time. Do **not** guess scope strings. (eBay's own getConversations reference lists `https://api.ebay.com/oauth/api_scope/commerce.message`; re-confirm against the live docs before requesting it.)

### Offers — Best Offers and Negotiation API
- Buyer Best Offers on the owner's listings are read through the Trading API `GetBestOffers` call.
- Seller-initiated discounted offers use the Negotiation API (`findEligibleItems`, `sendOfferToInterestedBuyers`).
- Scopes: **not yet verified** — confirm the exact scope strings from eBay's developer docs at build time. Do **not** guess scope strings.

### Identity — confirm the connected seller
- `GET https://apiz.ebay.com/commerce/identity/v1/user`
- Note the host is **apiz.ebay.com**, not api.ebay.com. Use this after consent to verify the connected seller is **dailydealsgb** (the user may be signed into a different eBay account in the browser).
- Required scope (verified): `https://api.ebay.com/oauth/api_scope/commerce.identity.readonly`

## OAuth 2.0 — verified parameters

Sources: eBay developer docs (via the databaaba guide, updated 5 Dec 2026), eBay Sell Fulfillment API spec, hendt/ebay-api README. Verified 11 Dec 2026, 13:54 GMT.

- **Flow:** OAuth 2.0 authorization code grant (3-legged). Choose **OAuth, NOT Auth'n'Auth** — Auth'n'Auth tokens do not authorise REST Sell API calls.
- **Authorize endpoint:** `https://auth.ebay.com/oauth2/authorize`
- **Token endpoint:** `https://api.ebay.com/identity/v1/oauth2/token`
- **Token exchange:** HTTP Basic auth `base64(AppID:CertID)`, body `application/x-www-form-urlencoded`, `grant_type=authorization_code`, `redirect_uri=<RuName>`.
- **`redirect_uri` is the RuName** (for example `YourApp-YourApp-PRD-...`), **not a URL** — in both the authorize call and the token exchange. The real callback URL is configured separately on the RuName as its "auth accepted URL".
- **Access token:** 2 hours. **Refresh token:** ~18 months, does **not** rotate — store once at connect time. A refresh grant must **not** send `scope` (a wider scope returns a 400 error).
- **API hosts:** `api.ebay.com`, `apiz.ebay.com`, `auth.ebay.com`.
- **Read-only scopes verified for orders:**
  - `https://api.ebay.com/oauth/api_scope/sell.fulfillment.readonly`
  - `https://api.ebay.com/oauth/api_scope/sell.account.readonly`
  - `https://api.ebay.com/oauth/api_scope/commerce.identity.readonly`
- **Production keyset** from developer.ebay.com: App ID (Client ID), Cert ID (Client Secret), Dev ID. One keyset serves every seller. Cert ID is shown only once at generation.

## RuName gotchas (verified)

1. Creating an eBay Redirect URL (RuName) is gated behind a **"Confirm your Legal Address"** form (legal name, business name, postal address) — fill and save it first, or no RuName is produced.
2. On the RuName row set: a **Display Title**, a real **privacy-policy URL** (eBay requires one), the **auth accepted URL** `https://agent.meta.ai/api/hatch/oauth/callback`, and flip **OAuth Enabled ON**.
3. Set the accepted URL on a **freshly created** RuName — editing an existing RuName's accepted URL does not reliably persist. A blank accepted URL falls back to eBay's generic success page instead of the callback.
4. After consent, verify with getUser that the connected seller is dailydealsgb.

## Status — developer account

- Developer account **dailygb** registered 11 Dec 2026, 14:00 GMT. eBay is reviewing it; access is pending approval, which takes **at least one business day** — expected **Monday 14 Dec 2026**.
- Until approval, no keyset / App ID / Cert ID / RuName can be created and no API connection is possible.
- A one-off approval check is set for **Mon 14 Dec 2026, 10:00 GMT**: ask whether eBay approved the account; if yes, walk through the steps below; if not, do not invent a keyset — check again Tuesday.
- A secure eBay API connect link (read-only scopes above) was sent to the owner on 11 Dec 2026, 13:55 GMT, for use after the keyset exists.

## Monday steps (once approved)

1. developer.ebay.com → **Application Keys** → **Create a keyset** → **Production**. Name it e.g. "dailydealsgb Notifications". Copy the App ID and Cert ID (Cert ID shows only once).
2. **User Tokens** → **Add eBay Redirect URL** (RuName). First fill "Confirm your Legal Address" if eBay asks — no RuName without it. On the RuName set Display Title + a real privacy-policy URL + auth accepted URL `https://agent.meta.ai/api/hatch/oauth/callback` + **OAuth Enabled ON**. Use a fresh RuName.
3. Click the secure eBay API connect link, enter App ID / Cert ID / RuName, approve eBay's consent (read-only).
4. Verify with getUser that the connected seller is dailydealsgb, then run the first live getOrders check.

## Build after connect

1. **First live check:** getUser (confirm dailydealsgb) + getOrders (last 90 days) — must return in seconds.
2. **Rebuild the Notification Center on API data:** orders / offers / messages, no browser, no signed-in Chrome needed. Keep the slow browser check only as a fallback until the API is proven.
3. **GitHub-hosted link version:** project on GitHub, accessible from anywhere via a link, live data on mobile, updates even with the laptop off.
4. **Set a reminder** before the ~18-month refresh-token expiry.

## Reassurance (already given to the owner, 11 Dec 2026)

- The developer account is **separate** from the seller account dailydealsgb — no harm to listings, orders or payouts. The review is standard for new developer accounts and checks only the developer registration.
- API access is **read-only**; the owner can revoke the app's access anytime in eBay settings.
- The seller account's **payout hold / identity verification (deadline 21 Dec 2026)** is a **separate matter**, unaffected by the developer review. The owner must act on that himself (it needs his personal/bank details).

## Secrets

No App ID, Cert ID, RuName value, token or password is ever stored in this repository. Credentials live in the secure connector only. The helper in `ebay-api/helpers.py` reads the credential through the connector at call time.
