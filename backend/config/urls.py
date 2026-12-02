from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.db import connection
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


def health_check(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1;")
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    return JsonResponse({
        "status": "ok",
        "service": "MediCare Backend API",
        "database": db_status,
    })


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),
    path("api/v1/", include("tenants.urls")),
    path("api/v1/", include("accounts.urls")),
    path("api/v1/", include("doctors.urls")),
    path("api/v1/", include("appointments.urls")),
    path("api/v1/", include("diagnostics.urls")),
    path("api/v1/", include("billing.urls")),
    path("api/v1/", include("prescriptions.urls")),

    # Swagger API Documentation (Swagger Only)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]