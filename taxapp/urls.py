from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('taxrate', views.show_tax_rate, name='taxrate'),
    path('<int:number>', views.calculate_tax, name='calculate_tax'),
]