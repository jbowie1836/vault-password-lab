"""Read the latest offline inventory. The app talks only to local Vault."""
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


URL = "http://127.0.0.1:8200/v1/secret/data/vault-password-lab/app"


def inventory():
    token = os.getenv("VAULT_TOKEN")
    if not token:
        raise RuntimeError("Missing VAULT_TOKEN: use the short-lived demo reader.")
    client = build_opener(ProxyHandler({}), NoRedirects())
    req = Request(URL, headers={"X-Vault-Token": token})
    with client.open(req, timeout=4) as response:
        return json.load(response)["data"]["data"]


if __name__ == "__main__":
    try:
        values = inventory()
    except (RuntimeError, HTTPError, URLError, TimeoutError, KeyError, ValueError) as err:
        sys.exit(str(err) if isinstance(err, RuntimeError) else "Vault read failed; no fallback.")
    print(f"Vault supplied {len(values)} demo passwords; values not displayed.")
