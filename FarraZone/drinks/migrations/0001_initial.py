from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('bars', '0001_initial'),  # Aseguramos que bars esté antes
    ]

    operations = [
        migrations.CreateModel(
            name='TipoBebida',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('nombre', models.CharField(db_index=True, max_length=100)),
            ],
        ),
        migrations.CreateModel(
            name='Marca',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('nombre', models.CharField(max_length=100)),
                ('activo', models.BooleanField(default=True, db_index=True)),
                ('tipo_bebida', models.ForeignKey(on_delete=models.CASCADE, to='drinks.tipobebida')),
            ],
        ),
        migrations.CreateModel(
            name='BebidaBar',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('mililitros', models.IntegerField()),
                ('cantidad_botella', models.IntegerField(default=1)),
                ('descripcion', models.TextField(blank=True)),
                ('imagen_url', models.URLField(blank=True)),
                ('precio', models.DecimalField(decimal_places=2, db_index=True, max_digits=10)),
                ('disponibilidad', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('bar', models.ForeignKey(db_index=True, on_delete=models.CASCADE, to='bars.gestorbar')),
                ('marca', models.ForeignKey(db_index=True, on_delete=models.CASCADE, to='drinks.marca')),
            ],
        ),
    ]