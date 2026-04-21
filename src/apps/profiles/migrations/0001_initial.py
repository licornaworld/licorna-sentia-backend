from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ParentProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("display_name", models.CharField(max_length=120)),
                ("relationship_to_child", models.CharField(blank=True, max_length=120)),
                ("notes", models.TextField(blank=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="parent_profiles", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name="ChildProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("first_name", models.CharField(max_length=80)),
                ("nickname", models.CharField(blank=True, max_length=80)),
                ("birth_date", models.DateField()),
                ("sex", models.CharField(blank=True, max_length=30)),
                ("notes", models.TextField(blank=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="child_profiles", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.AddIndex(model_name="parentprofile", index=models.Index(fields=["user", "created_at"], name="profiles_pa_user_id_7ce98b_idx")),
        migrations.AddIndex(model_name="childprofile", index=models.Index(fields=["user", "created_at"], name="profiles_ch_user_id_a269b8_idx")),
    ]
