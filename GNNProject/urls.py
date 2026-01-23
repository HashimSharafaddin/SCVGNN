
from django.contrib import admin
from django.urls import path, include

import users.urls
from GNNProject import views, settings
from django.conf.urls.static import static

handler404 = "apps.home.views.error_404"
handler500 = "apps.home.views.error_500"

urlpatterns = [
    path('admin/', admin.site.urls),

    path("", include("apps.authentication.urls")),
    path("", include("apps.home.urls")),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
