# Generated for CyberQuiz 0.0.6

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_event"),
    ]

    operations = [
        migrations.AddField(
            model_name="testresult",
            name="department",
            field=models.CharField(
                default="Не указано",
                max_length=100,
                verbose_name="Подразделение сотрудника",
            ),
        ),
    ]
