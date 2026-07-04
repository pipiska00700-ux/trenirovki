from django.utils import timezone

from django.core.validators import MinLengthValidator
from django.db import models
from django.utils.text import slugify


# Create your models here.
class Tren(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    execution_steps = models.TextField(null=True, blank=True)
    complexity = models.IntegerField()
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True)
    type = models.CharField(max_length=200, blank=True, null=True)
    slug2 = models.SlugField(max_length=200, blank=True, null=True)
    icon = models.CharField(max_length=10, blank=True, null=True, default='💪')

    def __str__(self):
        return f'{self.name} -  {self.type}, {self.icon}'

    def save(self, *args, **kwargs):
        if not self.slug2 or self.slug2.strip() == "":
            self.slug2 = slugify(self.type)
        super().save(*args, **kwargs)


class Feedbacks(models.Model):
    name = models.CharField(
        max_length=55,
        validators=[
            MinLengthValidator(2, 'имя должно содержать не менее 2 символов')
        ],
        default='noname'
    )
    surname = models.CharField(
        max_length=55,
        validators=[
            MinLengthValidator(2, 'имя должно содеражть не менее 2 символов')
        ],
        default='noname',
    )
    date_of_birth = models.DateField(
        null=True,
        blank=True,
        default=timezone.now,
    )
    feedback = models.TextField(
        max_length=555,
        validators=[
            MinLengthValidator(8, 'отзыв должен содержать не менее 8 символов')
        ],
    )

    def __str__(self):
        return f'{self.name} - {self.surname}'



