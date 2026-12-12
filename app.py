"""Training sample: all names are fictional and every host ends in .invalid.
No database driver is loaded. Nothing connects to these hosts.
"""


# Insecure legacy job: duplicates the same passwords outside the URLs.
LEGACY = {
    "orders_password": "QyHRYClsYMslAkbBDS96gh0lNn",
    "billing_password": "EAEeH8bUb42kxwQDdNhQ3yuirA",
    "catalog_password": "7lnVvQcV7cJngGvljDoKGj5Ctf",
    "ledger_password": "43vCDNZwVISbs3lYz6rhIrKe7S",
    "returns_password": "bUndr4pwaRr7L5QYbCNTuSYifM",
    "search_password": "P2nX8tyZcgtjTZ3Z91PsbRrnT3",
    "metrics_password": "spWQyTZYdVu5sp91VIkUUfyEhd",
    "shipping_password": "F7wbmmC6bKfzEIq4SmDlu06nFk",
    "products_password": "hj61OW4smdZ4RS3S90I80KpXrP",
    "archive_password": "0q7WnAlut7m06XcQ5tdVC8Yu8U",
    "sessions_password": "Gz6d4y0HXngtBqs6Vlb7EK9f8d",
    "events_password": "9xv5JWjs7NBfmjg0oVLaDXZSRz",
}


def inventory():
    return {
        "orders": "postgresql://orders_svc:QyHRYClsYMslAkbBDS96gh0lNn@orders.db.invalid:5432/orders",
        "billing": "mysql://billing_svc:EAEeH8bUb42kxwQDdNhQ3yuirA@billing.db.invalid:3306/billing",
        "catalog": "mongodb://catalog_svc:7lnVvQcV7cJngGvljDoKGj5Ctf@catalog.db.invalid:27017/catalog",
        "ledger": "postgresql://ledger_svc:43vCDNZwVISbs3lYz6rhIrKe7S@ledger.db.invalid:5432/ledger",
        "returns": "mysql://returns_svc:bUndr4pwaRr7L5QYbCNTuSYifM@returns.db.invalid:3306/returns",
        "search": "mongodb://search_svc:P2nX8tyZcgtjTZ3Z91PsbRrnT3@search.db.invalid:27017/search",
        "metrics": "postgresql://metrics_svc:spWQyTZYdVu5sp91VIkUUfyEhd@metrics.db.invalid:5432/metrics",
        "shipping": "mysql://shipping_svc:F7wbmmC6bKfzEIq4SmDlu06nFk@shipping.db.invalid:3306/shipping",
        "products": "mongodb://products_svc:hj61OW4smdZ4RS3S90I80KpXrP@products.db.invalid:27017/products",
        "archive": "postgresql://archive_svc:0q7WnAlut7m06XcQ5tdVC8Yu8U@archive.db.invalid:5432/archive",
        "sessions": "mysql://sessions_svc:Gz6d4y0HXngtBqs6Vlb7EK9f8d@sessions.db.invalid:3306/sessions",
        "events": "mongodb://events_svc:9xv5JWjs7NBfmjg0oVLaDXZSRz@events.db.invalid:27017/events",
    }


if __name__ == "__main__":
    print(f"{len(inventory())} embedded database URLs; no connections attempted.")
