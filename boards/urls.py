
from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from boards.views import index

app_name = 'boards'

urlpatterns = [
    path('', views.index, name='index'),
    path('order/confirmation/<int:order_id>/', views.order_confirmation, name='order_confirmation'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]



