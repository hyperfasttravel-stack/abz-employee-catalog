from django.db import models

class Employee(models.Model):
    full_name = models.CharField('ФИО', max_length=255)
    position = models.CharField('Должность', max_length=255)
    hire_date = models.DateField('Дата приёма')
    salary = models.DecimalField('Зарплата', max_digits=12, decimal_places=2)
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='subordinates',
        verbose_name='Начальник',
    )
    photo = models.ImageField('Фото', upload_to='employees/', blank=True, null=True)

    class Meta:
        ordering = ['full_name']
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f'{self.full_name} — {self.position}'