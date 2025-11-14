from django.db import models

# Модель для хранения имён пользователей
class UserName(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='Имя пользователя'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Имя пользователя'
        verbose_name_plural = 'Имена пользователей'