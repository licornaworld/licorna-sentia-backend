from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("profiles", "0001_initial"),
        ("questionnaires", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="AssessmentDimension",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("target", models.CharField(choices=[("parent", "Parent"), ("child", "Child")], max_length=20)),
                ("code", models.CharField(max_length=120)),
                ("name", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True)),
            ],
            options={"unique_together": {("target", "code")}},
        ),
        migrations.CreateModel(
            name="AssessmentSubdimension",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("code", models.CharField(max_length=120)),
                ("name", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True)),
                ("dimension", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="subdimensions", to="assessments.assessmentdimension")),
            ],
        ),
        migrations.CreateModel(
            name="QuestionnaireScoringRule",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("weight", models.FloatField(default=1.0)),
                ("score_multiplier", models.FloatField(default=1.0)),
                ("config", models.JSONField(blank=True, default=dict)),
                ("choice", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="questionnaires.questionchoice")),
                ("dimension", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="scoring_rules", to="assessments.assessmentdimension")),
                ("question", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="scoring_rules", to="questionnaires.question")),
                ("questionnaire", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="scoring_rules", to="questionnaires.questionnaire")),
                ("subdimension", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="scoring_rules", to="assessments.assessmentsubdimension")),
            ],
        ),
        migrations.CreateModel(
            name="ProfileAssessmentSnapshot",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("target", models.CharField(choices=[("parent", "Parent"), ("child", "Child")], max_length=20)),
                ("engine_version", models.CharField(default="v1", max_length=20)),
                ("scores", models.JSONField(default=dict)),
                ("explanations", models.JSONField(default=dict)),
                ("child_profile", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="assessment_snapshots", to="profiles.childprofile")),
                ("parent_profile", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="assessment_snapshots", to="profiles.parentprofile")),
                ("questionnaire", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="assessment_snapshots", to="questionnaires.questionnaire")),
                ("questionnaire_response", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="assessment_snapshots", to="questionnaires.questionnaireresponse")),
            ],
        ),
        migrations.AddIndex(model_name="profileassessmentsnapshot", index=models.Index(fields=["target", "created_at"], name="assessments_target_0b23d9_idx")),
    ]
