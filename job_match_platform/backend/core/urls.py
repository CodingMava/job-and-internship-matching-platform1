from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # We will add app urls here later if we were implementing full views, 
    # but for this scope we might just do models or simple viewsets.
    # Leaving placeholders.
    # path('api/accounts/', include('accounts.urls')),
    # path('api/jobs/', include('jobs.urls')),
]
