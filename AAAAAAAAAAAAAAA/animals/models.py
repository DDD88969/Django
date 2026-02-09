from django.db import models

class Animal(models.Model):
    class Category(models.TextChoices):
        CAT = "cat", "Кот"
        DOG = "dog", "Собака"

    STATUS_CHOICES = [
        ('in_shelter', 'В приюте'),
        ('adopted', 'Забрали'),
    ]

    name = models.CharField("Имя", max_length=120)
    description = models.TextField("Описание")
    image = models.ImageField("Фото", upload_to="animals/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(
        "Категория",
        max_length=16,
        choices=Category.choices,
        default=Category.CAT,
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='in_shelter',
        verbose_name='Статус'
    )

    def __str__(self) -> str:
        return self.name
