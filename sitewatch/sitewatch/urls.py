"""
URL configuration for sitewatch project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from watch.views import page_not_found

# from watch.views import index, categories
#from watch import views


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('watch/', index), 1
    # path('', index), 2
    # path('cats/', categories), 2
    # path('', views.index), 3
    # path('cats/', views.categories), 3
    path('', include('watch.urls')),

]

handler404 = page_not_found
