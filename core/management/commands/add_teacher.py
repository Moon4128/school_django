from django.core.management.base import BaseCommand
from core.models import Teacher, Subject

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        first_name = input("Ім'я: ")
        last_name = input("Прізвище: ")
        subject_name = input("Предмет: ")

        if not Subject.objects.filter(name=subject_name).exists():
            print("Предмет не знайдено!")
            return

        subject = Subject.objects.get(name=subject_name)

        Teacher.objects.create(
            first_name=first_name,
            last_name=last_name,
            subject=subject
        )

        print("Вчителя додано")