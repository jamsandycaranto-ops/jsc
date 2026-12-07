from django.db import migrations, models


def fill_legacy_values(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    database = schema_editor.connection.alias
    seen_emails = set()

    for student in Student.objects.using(database).order_by("pk").iterator():
        updates = {}
        email = student.email
        if email in seen_emails:
            email = f"student{student.pk}@example.com"
            suffix = 1
            while email in seen_emails:
                email = f"student{student.pk}-{suffix}@example.com"
                suffix += 1
            updates["email"] = email
        seen_emails.add(email)

        if not student.student_id:
            updates["student_id"] = f"LEGACY-{student.pk}"
        if not student.last_name:
            updates["last_name"] = ""
        if updates:
            Student.objects.using(database).filter(pk=student.pk).update(**updates)


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0002_student_email"),
    ]

    operations = [
        migrations.RenameField(
            model_name="student",
            old_name="name",
            new_name="first_name",
        ),
        migrations.AlterField(
            model_name="student",
            name="first_name",
            field=models.CharField(max_length=80),
        ),
        migrations.AlterField(
            model_name="student",
            name="course",
            field=models.CharField(max_length=80),
        ),
        migrations.AddField(
            model_name="student",
            name="middle_name",
            field=models.CharField(blank=True, max_length=80, null=True),
        ),
        migrations.AddField(
            model_name="student",
            name="last_name",
            field=models.CharField(default="", max_length=80),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="year_level",
            field=models.IntegerField(default=1),
        ),
        migrations.AddField(
            model_name="student",
            name="student_id",
            field=models.CharField(default="", max_length=20),
            preserve_default=False,
        ),
        migrations.RunPython(fill_legacy_values, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="student",
            name="email",
            field=models.EmailField(default="example@example.com", max_length=254, unique=True),
        ),
        migrations.AlterField(
            model_name="student",
            name="student_id",
            field=models.CharField(max_length=20, unique=True),
        ),
    ]
