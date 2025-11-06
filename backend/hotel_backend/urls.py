from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse('<h1>Welcome to Hotel Management System</h1><p>Backend is running successfully!</p><ul><li><a href="/admin/">Admin Panel</a></li><li><a href="/api/">API Endpoints</a></li></ul>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('api/', include('hotel_app.urls')),
]