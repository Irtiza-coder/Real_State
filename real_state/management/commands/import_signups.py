import csv
from django.core.management.base import BaseCommand
from real_state.models import sign_up
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Import signups from signups.csv'

    def handle(self, *args, **kwargs):
        with open('signups.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                sign_up.objects.create(
                    fname=row['fname'],
                    lname=row['lname'],
                    email=row['email'],
                    password=make_password(row['password'])  # Securely hash password
                )
        self.stdout.write(self.style.SUCCESS('✅ Signups imported successfully!'))
