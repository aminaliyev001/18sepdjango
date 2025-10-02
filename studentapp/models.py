from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=150)
    content = models.TextField(blank=True)

    class Meta:
        ordering = ('id',)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name  = models.CharField(max_length=50)
    email      = models.EmailField(unique=True)
    age        = models.PositiveIntegerField()
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,   
        null=True, blank=True,
        related_name='students'
    )

    class Meta:
        ordering = ('-created_at',)
        indexes  = [models.Index(fields=['email'])]

    def __str__(self):
        return f'{self.first_name} {self.last_name}'