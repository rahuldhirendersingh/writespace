from django.db import models
from django.utils import timezone

# Create your models here.
class Blog(models.Model):
    TECHNOLOGIES = [
        ('PY', 'PYTHON'),
        ('JS', 'JAVASCRIPT'),
        ('GO', 'GOLANG'),
    ]
    title = models.CharField(max_length=100)
    topic = models.CharField(max_length=2, choices=TECHNOLOGIES)
    image = models.ImageField(upload_to='blog_imgs')
    author = models.CharField(max_length=100)
    time = models.DateTimeField(default=timezone.now)
    description = models.TextField()

    def __str__(self):
        return self.title

