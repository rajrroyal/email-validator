#!/usr/bin/env python
"""Load disposable domains and domain reputation into the database."""
import os
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

from apps.validation.seed_data import seed_validation_data


def main() -> None:
    stats = seed_validation_data()
    print("Validation data seeded successfully.")
    print(f"Disposable domains created: {stats['disposable_domains_created']}")
    print(f"Disposable domains total: {stats['disposable_domains_total']}")
    print(f"Trusted reputation created: {stats['trusted_reputation_created']}")
    print(f"Disposable reputation created: {stats['disposable_reputation_created']}")
    print(f"Domain reputation total: {stats['domain_reputation_total']}")


if __name__ == "__main__":
    main()
