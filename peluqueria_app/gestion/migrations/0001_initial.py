from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Peluquero',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('nombre', models.CharField(max_length=100, unique=True)),
                    ('activo', models.BooleanField(default=True))],
        ),
        migrations.CreateModel(
            name='Cita',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('cliente', models.CharField(max_length=100)),
                    ('email', models.EmailField(blank=True, max_length=254)),
                    ('telefono', models.CharField(blank=True, max_length=20)),
                    ('fecha', models.DateTimeField()),
                    ('notas', models.TextField(blank=True)),
                    ('peluquero', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='citas', to='gestion.peluquero'))],
            options={'ordering': ['fecha']},
        ),
    ]
