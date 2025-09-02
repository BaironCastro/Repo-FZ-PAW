from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('reservations', '0006_alter_tiporeserva_nombre'),
    ]

    operations = [
        migrations.AlterField(
            model_name='reserva',
            name='estado',
            field=models.CharField(choices=[('ACTIVA', 'Activa'), ('CANCELADA', 'Cancelada'), ('PENDIENTE_POR_PAGO', 'Pendiente por Pago'), ('POR PAGAR', 'Por Pagar'), ('RECHAZADA', 'Rechazada'), ('ASISTIO', 'Asistió'), ('NO_ASISTIO', 'No Asistió')], default='ACTIVA', max_length=100),
        ),
        migrations.AddField(
            model_name='reserva',
            name='monto_reserva',
            field=models.DecimalField(decimal_places=2, default=0, help_text='Monto original de la reserva sin incluir comisiones', max_digits=10),
        ),
    ]
