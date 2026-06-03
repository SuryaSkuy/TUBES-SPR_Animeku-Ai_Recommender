from django.contrib import admin
from django.urls import path
from recommender import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), # Halaman utama langsung diarahkan ke mesin pencari
]