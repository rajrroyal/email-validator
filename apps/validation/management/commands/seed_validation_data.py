from django.core.management.base import BaseCommand

from apps.validation.seed_data import seed_validation_data


class Command(BaseCommand):
    help = "Seed disposable domains and domain reputation tables from the built-in blocklist."

    def handle(self, *args, **options):
        stats = seed_validation_data()
        self.stdout.write(self.style.SUCCESS("Validation data seeded successfully."))
        self.stdout.write(
            f"Disposable domains created: {stats['disposable_domains_created']} "
            f"(total: {stats['disposable_domains_total']})"
        )
        self.stdout.write(
            f"Trusted reputation created: {stats['trusted_reputation_created']}"
        )
        self.stdout.write(
            f"Disposable reputation created: {stats['disposable_reputation_created']} "
            f"(total reputation rows: {stats['domain_reputation_total']})"
        )
