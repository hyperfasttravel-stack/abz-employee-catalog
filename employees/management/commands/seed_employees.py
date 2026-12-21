import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from employees.models import Employee

FIRST_NAMES = ['Иван', 'Пётр', 'Алексей', 'Мария', 'Ольга', 'Анна', 'Сергей', 'Дмитрий', 'Екатерина', 'Наталья']
LAST_NAMES = ['Иванов', 'Петров', 'Сидоров', 'Кузнецов', 'Смирнов', 'Попов', 'Волков', 'Морозов', 'Новиков', 'Фёдоров']
POSITIONS = ['Стажёр', 'Разработчик', 'Старший разработчик', 'Тимлид', 'Менеджер', 'Директор']

class Command(BaseCommand):
    help = 'Заполняет базу 50 000 сотрудников с 5 уровнями иерархии'

    def handle(self, *args, **options):
        Employee.objects.all().delete()
        total = 50000
        levels = 5
        per_level = total // levels

        # Создаём верхний уровень (генеральный директор)
        ceo = Employee.objects.create(
            full_name='Генеральный Директор',
            position='Директор',
            hire_date=date(2010, 1, 1),
            salary=500000,
            parent=None,
        )
        current_parents = [ceo]

        for level in range(1, levels):
            new_parents = []
            for _ in range(per_level):
                parent = random.choice(current_parents)
                full_name = f'{random.choice(LAST_NAMES)} {random.choice(FIRST_NAMES)} {level}'
                emp = Employee.objects.create(
                    full_name=full_name,
                    position=random.choice(POSITIONS),
                    hire_date=date(2015, 1, 1) + timedelta(days=random.randint(0, 3000)),
                    salary=random.randint(30000, 250000),
                    parent=parent,
                )
                new_parents.append(emp)
            current_parents = new_parents
            self.stdout.write(f'Уровень {level}: создано {len(new_parents)} сотрудников')

        # Добираем до 50 000
        remaining = total - Employee.objects.count()
        for _ in range(remaining):
            parent = random.choice(Employee.objects.all()[:500])
            Employee.objects.create(
                full_name=f'{random.choice(LAST_NAMES)} {random.choice(FIRST_NAMES)}',
                position=random.choice(POSITIONS),
                hire_date=date(2015, 1, 1) + timedelta(days=random.randint(0, 3000)),
                salary=random.randint(30000, 250000),
                parent=parent,
            )
        self.stdout.write(self.style.SUCCESS(f'Итого сотрудников: {Employee.objects.count()}'))