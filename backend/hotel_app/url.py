from django.url import path
from django.http import HttpResponse

def api_home(request):
    return HttpResponse("""
    <h1>Hotel Management API</h1>
    <p>API endpoints will be available here soon!</p>
    <ul>
        <li>/api/rooms/ - Room management</li>
        <li>/api/guests/ - Guest management</li>
        <li>/api/bookings/ - Booking management</li>
    </ul>
    """)

urlpatterns = [
    path('', api_home, name='api_home'),
]