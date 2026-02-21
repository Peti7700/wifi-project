from django.contrib import admin
from django.urls import path
from networks import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('zdroje/', views.references, name='references'),
    path('pasma/', views.bands, name='bands'), 
    path('technologie/', views.technologies, name='technologies'),
    path('legislativa/', views.legislativa, name='legislativa'),
    path('moj-nazor/', views.moj_nazor, name='moj_nazor'),
]
