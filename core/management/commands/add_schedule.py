from django.core.management.base import BaseCommand
from core.models import Schedule, Subject, SchoolClass, Teacher
from datetime import time

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        day = input("День (Mon/Tue/...): ")
        time_input = input("Час (HH:MM): ")
        hour, minute = map(int, time_input.split(":"))

        subject_name = input("Предмет: ")
        class_name = input("Клас: ")
        teacher_last_name = input("Прізвище вчителя: ")

        if not Subject.objects.filter(name=subject_name).exists():
            print("Предмет не знайдено")
            return

        if not SchoolClass.objects.filter(name=class_name).exists():
            print("Клас не знайдено")
            return

        if not Teacher.objects.filter(last_name=teacher_last_name).exists():
            print("Вчителя не знайдено")
            return

        Schedule.objects.create(
            day=day,
            start_time=time(hour, minute),
            subject=Subject.objects.get(name=subject_name),
            school_class=SchoolClass.objects.get(name=class_name),
            teacher=Teacher.objects.get(last_name=teacher_last_name)
        )

        print("Урок додано в розклад")