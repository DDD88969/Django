# Generated manually (equivalent to `makemigrations` for Animal model)
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Animal",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="Имя")),
                ("description", models.TextField(verbose_name="Описание")),
                ("image", models.ImageField(blank=True, null=True, upload_to="animals/", verbose_name="Фото")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Создано")),
            ],
            options={
                "verbose_name": "Животное",
                "verbose_name_plural": "Животные",
                "ordering": ["-created_at"],
            },
        ),
    ]


