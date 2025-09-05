# proj2_schooladmin/urls.py
from django.contrib import admin
from django.urls import path, include
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('signin/', views.sign_in, name='signin'),
    path('signup/', views.sign_up, name='signup'),
    path('logout/', views.log_out, name='log_out'),
    path('students/', include('student.urls')),  # your student app
]
