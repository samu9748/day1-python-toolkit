from django.db import models
from django.core.validators import RegexValidator


class Student(models.Model):

    name = models.CharField(max_length=100)

    age = models.PositiveIntegerField(default=18)

    email = models.EmailField(unique=True)

    phone = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[0-9]{10}$',
                message='Phone number must contain exactly 10 digits.'
            )
        ]
    )

    COURSE_CHOICES = [
        ('Python Full Stack', 'Python Full Stack'),
        ('Java Full Stack', 'Java Full Stack'),
        ('Data Science', 'Data Science'),
        ('Machine Learning', 'Machine Learning'),
        ('Web Development', 'Web Development'),
        ('Software Testing', 'Software Testing'),
    ]

    course = models.CharField(max_length=100, choices=COURSE_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name