from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class BlogPost(models.Model):
    owner = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField('Название',max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    text = models.TextField('Текст публикации')

    class Meta:
        ordering = ['-date_added','-pk']
