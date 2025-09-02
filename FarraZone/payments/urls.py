from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    # URLs para MetodoPago
    path('metodo-pago/', views.MetodoPagoListView.as_view(), name='metodo_pago_list'),
    path('metodo-pago/crear/', views.MetodoPagoCreateView.as_view(), name='metodo_pago_create'),
    path('metodo-pago/<int:pk>/', views.MetodoPagoDetailView.as_view(), name='metodo_pago_detail'),
    path('metodo-pago/<int:pk>/editar/', views.MetodoPagoUpdateView.as_view(), name='metodo_pago_update'),
    path('metodo-pago/<int:pk>/eliminar/', views.MetodoPagoDeleteView.as_view(), name='metodo_pago_delete'),

    # URLs para Pago
    path('pago/', views.PagoListView.as_view(), name='pago_list'),
    path('pago/crear/', views.PagoCreateView.as_view(), name='pago_create'),
    path('pago/<int:pk>/', views.PagoDetailView.as_view(), name='pago_detail'),
    path('pago/<int:pk>/editar/', views.PagoUpdateView.as_view(), name='pago_update'),
    path('pago/<int:pk>/eliminar/', views.PagoDeleteView.as_view(), name='pago_delete'),
    path('factura/<int:pk>/', views.FacturaDetailView.as_view(), name='factura_detail'),
    path('reporte-pagos/', views.ReportePagosView.as_view(), name='reporte_pagos'),
    
    # URLs para pagos
    path('procesar-pago-mp/<int:reserva_id>/', views.procesar_pago_mp, name='procesar_pago_mp'),
    path('procesar-pago-efectivo/<int:reserva_id>/', views.procesar_pago_efectivo, name='procesar_pago_efectivo'),
    path('pago-exitoso/<int:pago_id>/', views.pago_exitoso, name='pago_exitoso'),
    path('pago-pendiente/<int:pago_id>/', views.pago_pendiente, name='pago_pendiente'),
    path('pago-error/<int:pago_id>/', views.pago_error, name='pago_error'),
    path('confirmacion-efectivo/<int:pago_id>/', views.confirmacion_efectivo, name='confirmacion_efectivo'),
    
    # Webhook para Mercado Pago - debe ser accesible desde internet
    path('pagos/webhook/', views.webhook_mercado_pago, name='webhook_mp'),
]
