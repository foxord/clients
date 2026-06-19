from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Client(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="Полное имя")
    email = models.EmailField(max_length=100, unique=True, verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, null=True, unique=True, verbose_name="Телефон")
    registration_date = models.DateField(default=timezone.now, verbose_name="Дата регистрации")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"

    def __str__(self):
        return self.full_name

    def clean(self):
        if not self.full_name or self.full_name.strip() == '':
            raise ValidationError(
                {'full_name': 'Полное имя клиента не может быть пустым.'}
            )

        if self.email and '@' not in self.email:
            raise ValidationError(
                {'email': 'Email должен содержать символ «@».'}
            )

        if Client.objects.filter(email=self.email).exclude(pk=self.pk).exists():
            raise ValidationError(
                {'email': 'Клиент с таким email уже существует.'}
            )

        if self.phone and self.phone.strip() != '':
            if Client.objects.filter(phone=self.phone).exclude(pk=self.pk).exists():
                raise ValidationError(
                    {'phone': 'Клиент с таким телефоном уже существует.'}
                )

        if self.registration_date and self.registration_date > timezone.now().date():
            raise ValidationError(
                {'registration_date': 'Дата регистрации не может быть в будущем.'}
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)