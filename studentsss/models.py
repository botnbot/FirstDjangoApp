from django.db import models
from django.db.models import CharField, TextField, DateTimeField


# Create your models here.

class MyModel(models.Model):
    name = models.CharField(max_length=250)
    description = TextField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    FIRST_YEAR = 'first'
    SECOND_YEAR = 'second'
    THIRD_YEAR = 'third'
    FOURTH_YEAR = 'fourth'

    YEARS_IN_SCHOOL_CHoOISES = [
        (FIRST_YEAR, 'Первый курс'),
        (SECOND_YEAR, 'Второй курс'),
        (THIRD_YEAR, 'Третий курс'),
        (FOURTH_YEAR, 'Четвертый курс'),
    ]

    first_name = models.CharField(max_length=150, )
    last_name = models.CharField(max_length=150, verbose_name='Фамилия')
    year = models.CharField(max_length=6, choices=YEARS_IN_SCHOOL_CHoOISES, default=FIRST_YEAR, verbose_name='курс')
    email = models.EmailField(verbose_name='email')
    enrolment_date = models.DateTimeField()
    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        verbose_name = 'студент'
        verbose_name_plural = 'студенты'
        ordering = ['last_name', ]
