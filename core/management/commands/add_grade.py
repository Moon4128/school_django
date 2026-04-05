from django.core.management.base import BaseCommand
from core.models import Grade, Student, Subject
from datetime import date

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        student_last_name = input("Прізвище учня: ")
        subject_name = input("Предмет: ")

        if not Student.objects.filter(last_name=student_last_name).exists():
            print("Учня не знайдено")
            return

        if not Subject.objects.filter(name=subject_name).exists():
            print("Предмет не знайдено")
            return

        value = int(input("Оцінка: "))

        Grade.objects.create(
            student=Student.objects.get(last_name=student_last_name),
            subject=Subject.objects.get(name=subject_name),
            value=value,
            date=date.today()
        )

        print("Оцінку додано")