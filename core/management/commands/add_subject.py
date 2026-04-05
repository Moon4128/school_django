from django.core.management.base import BaseCommand
from core.models import Subject

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        name = input("Назва предмета: ")

        if Subject.objects.filter(name=name).exists():
            print("Такий предмет вже є!")
            return

        description = input("Опис: ")

        Subject.objects.create(name=name, description=description)
        print("Предмет додано")