from django.core.management.base import BaseCommand
from core.models import SchoolClass

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        name = input("Назва класу: ")

        if SchoolClass.objects.filter(name=name).exists():
            print("Такий клас вже є!")
            return

        year = int(input("Рік навчання: "))

        SchoolClass.objects.create(name=name, year=year)
        print("Клас додано")