from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('/')

urlpatterns = [
    path('admin/logout/', logout_view),
    path('admin/', admin.site.urls),
    path('captcha/', include('captcha.urls')),
    path('users/', include('users.urls')), 
    path('', include('products.urls')),    
    
    # ДОБАВЬТЕ ЭТУ СТРОКУ (проверьте, что папка называется basket)
    path('basket/', include('basket.urls', namespace='basket')), 
]