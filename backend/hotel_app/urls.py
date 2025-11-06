from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from django.http import HttpResponse

def debug_view(request):
    return HttpResponse("DEBUG: hotel_app URLs are working!")

# Create a router and register our viewsets
router = DefaultRouter()
router.register(r'rooms', views.RoomViewSet)
router.register(r'guests', views.GuestViewSet)
router.register(r'bookings', views.BookingViewSet)

urlpatterns = [
    path('debug/', debug_view),
    path('', include(router.urls)),
]