from django.contrib import admin
from django.urls import path, include  # 👈 add include here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),   # 👈 add this line to connect your app
]

