from django.urls import path
from . import views
urlpatterns = [
    path('home/',views.index,name='home'),
    path('insert/',views.create),
    path('update/<int:pk>', views.edit,name='edit'),
    path('delete/<int:pk>',views.delete,name='delete'),
    path('read/', views.read,name='read'),
]
