from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_view, name='chat'),
    path('<int:receiver_id>/', views.chat_view, name='chat'),
    path('send/<int:receiver_id>/', views.send_message, name='send_message'),
]
