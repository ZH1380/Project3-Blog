from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from blogs import views as blog_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/register/', blog_views.register, name='register'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('blogs.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
