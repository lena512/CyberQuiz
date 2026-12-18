from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0003_testresult_department"),
    ]

    operations = [
        migrations.AddField(
            model_name="testresult",
            name="course_code",
            field=models.CharField(
                choices=[
                    ("foundations", "Основы информационной безопасности"),
                    ("financial", "Финансовая кибербезопасность компании"),
                ],
                default="foundations",
                max_length=20,
                verbose_name="Курс",
            ),
        ),
    ]
