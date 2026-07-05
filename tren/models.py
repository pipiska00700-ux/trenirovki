from django.utils import timezone

from django.core.validators import MinLengthValidator
from django.db import models
from slugify import slugify

# Create your models here.



class Types(models.Model):
    type = models.CharField(null=True, blank=True, max_length=50)
    icon = models.CharField(null=True, blank=True, max_length=50, default='💪')
    slug2 = models.SlugField(max_length=100 , blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug2 or self.slug2.strip() == "":
            self.slug2 = slugify(self.type)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.type}, {self.slug2} {self.icon}'




class Tren(models.Model):
    name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    execution_steps = models.TextField(null=True, blank=True)
    complexity = models.IntegerField(null=True, blank=True)
    slug = models.SlugField(max_length=200, blank=True, null=True)
    type = models.ForeignKey(Types, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f'{self.name} - {self.type}'

    def save(self, *args, **kwargs):
        if not self.slug or self.slug.strip() == "":
            self.slug = slugify(self.name)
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
        return f'{self.name} - {self.surname} {self.date_of_birth}, {self.feedback}'



