"""Read-only eBay API helpers for the dailydealsgb dashboard.

Calls eBay through Muse's custom connector credential (connection name
``custom.ebay``). The credential itself — App ID, Cert ID, tokens, RuName —
lives in the secure connector only and never appears in this file, in
arguments, in environment variables or in logs.

Setup (one-off, owner does it after eBay approves the developer account):
    1. eBay Developers Program -> Production keyset (App ID / Cert ID).
    2. RuName with the auth accepted URL set on a freshly created RuName.
    3. OAuth consent (read-only scopes) through the connector link.

Functions here only READ data: orders and the connected user's identity.
No listing, revision, message or any other write is made from this module.

Runs where Muse's connector tooling lives (the dynamic_credentials helper
is part of the custom-connector-setup skill). No network call happens on
import; run it as a script to make a call.
"""

import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")

from dynamic_credentials import add_surrogate_to_request, read_json_response

CONNECTION_NAME = "custom.ebay"
ALLOWED_HOSTS = ["api.ebay.com", "apiz.ebay.com", "auth.ebay.com"]

ORDERS_URL = "https://api.ebay.com/sell/fulfillment/v1/order"
USER_URL = "https://apiz.ebay.com/commerce/identity/v1/user"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects on authenticated requests; verify the endpoint."""

    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _get(url, params=None):
    """GET an eBay API URL with the connector credential attached."""
    if params:
        url = url + "?" + urllib.parse.urlencode(params, doseq=True)
    request = urllib.request.Request(url, method="GET")
    request.add_header("Accept", "application/json")
    add_surrogate_to_request(request, CONNECTION_NAME, allowed_hosts=ALLOWED_HOSTS)
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        return read_json_response(response)


def get_user():
    """Return the connected seller's identity.

    GET https://apiz.ebay.com/commerce/identity/v1/user
    (host is apiz.ebay.com, not api.ebay.com).
    Use this after consent to confirm the connected seller is dailydealsgb.
    """
    return _get(USER_URL)


def get_orders(limit=50, offset=0, last_modified_from=None):
    """Return seller orders (Fulfillment API).

    GET https://api.ebay.com/sell/fulfillment/v1/order
    Default window is the last 90 days. Pass ``last_modified_from`` as an
    ISO 8601 timestamp (e.g. "2026-12-01T00:00:00.000Z") to fetch only
    orders changed since then, for incremental sync.
    """
    params = {"limit": limit, "offset": offset}
    if last_modified_from:
        params["filter"] = "lastmodifieddate:[{}..]".format(last_modified_from)
    return _get(ORDERS_URL, params)


def main(argv=None):
    """Small CLI: --user or --orders [--limit N] [--since TIMESTAMP]."""
    import argparse

    parser = argparse.ArgumentParser(description="Read-only eBay API calls.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--user", action="store_true", help="get connected user")
    group.add_argument("--orders", action="store_true", help="get orders")
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--since", default=None,
                        help="ISO 8601 timestamp for lastmodifieddate filter")
    args = parser.parse_args(argv)

    if args.user:
        result = get_user()
    else:
        result = get_orders(limit=args.limit, offset=args.offset,
                            last_modified_from=args.since)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
