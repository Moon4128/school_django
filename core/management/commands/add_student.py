from django.core.management.base import BaseCommand
from core.models import Student, SchoolClass

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        first_name = input("Ім'я: ")
        last_name = input("Прізвище: ")
        class_name = input("Клас: ")

        if not SchoolClass.objects.filter(name=class_name).exists():
            print("Клас не знайдено!")
            return

        school_class = SchoolClass.objects.get(name=class_name)

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            school_class=school_class
        )

        print("Учня додано")