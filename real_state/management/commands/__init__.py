import csv
from django.core.management.base import BaseCommand
from real_state.models import Property

class Command(BaseCommand):
    help = 'Import properties from CSV file'

    def handle(self, *args, **kwargs):
        with open('properties.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # Skip header

            for row in reader:
                Property.objects.create(
                    title=row[0],
                    city=row[1],
                    location=row[2],
                    purpose=row[3],
                    description=row[4],
                    price=row[5],
                    bedrooms=row[6],
                    bathrooms=row[7],
                    area=row[8],
                    area_unit=row[9],
                    contact_email=row[10],
                    contact_phone=row[11],
                    image=row[12],
                    property_type=row[13],
                )

        self.stdout.write(self.style.SUCCESS('✔ Properties imported successfully.'))
