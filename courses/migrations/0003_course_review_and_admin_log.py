from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def published_to_status(apps, schema_editor):
    """Courses that were published before stay published; the rest become drafts."""
    Course = apps.get_model('courses', 'Course')
    Course.objects.filter(is_published=True).update(status='published')


def status_to_published(apps, schema_editor):
    """The reverse, so this migration can be undone."""
    Course = apps.get_model('courses', 'Course')
    Course.objects.filter(status='published').update(is_published=True)


class Migration(migrations.Migration):

    dependencies = [
        ('courses', '0002_images'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # 1. Add the new fields next to the old is_published
        migrations.AddField(
            model_name='course',
            name='status',
            field=models.CharField(
                choices=[('draft', 'Draft'), ('pending', 'Waiting for review'), ('published', 'Published')],
                default='draft',
                max_length=10,
            ),
        ),
        migrations.AddField(model_name='course', name='review_note', field=models.TextField(blank=True)),
        migrations.AddField(model_name='course', name='submitted_at', field=models.DateTimeField(blank=True, null=True)),
        migrations.AddField(model_name='course', name='is_featured', field=models.BooleanField(default=False)),
        # 2. Copy is_published into status
        migrations.RunPython(published_to_status, status_to_published),
        # 3. Then remove is_published
        migrations.RemoveField(model_name='course', name='is_published'),
        # The activity log
        migrations.CreateModel(
            name='AdminAction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('action', models.CharField(max_length=200)),
                ('target', models.CharField(max_length=200)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('actor', models.ForeignKey(
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name='admin_actions',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={'ordering': ['-created_at', '-id']},
        ),
    ]
