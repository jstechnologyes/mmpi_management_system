"""
URL configuration for mmpi_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls), # Django-এর বিল্ট-ইন অ্যাডমিন প্যানেল
    path('', include('core.urls')),  # core অ্যাপের URL গুলো অন্তর্ভুক্ত করা হলো
    path('students/', include('students.urls')),  # students অ্যাপের URL গুলো অন্তর্ভুক্ত করা হলো
    path('teachers/', include('teachers.urls')), # teachers অ্যাপের URL গুলো অন্তর্ভুক্ত করা হলো
    path('finance/', include('finance.urls')),
    path('academics/', include('academics.urls')),
    # অন্যান্য অ্যাপের URL গুলো এখানে যোগ করা হবে
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# মিডিয়া ফাইল সার্ভ করার জন্য (ডেভেলপমেন্টের সময়)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
