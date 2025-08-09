from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tester/', include('tester.urls')),
    path('users/', include('users.urls')),
]
