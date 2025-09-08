# from django.urls import path
# from . import views

# urlpatterns = [
#     path('members/', views.members, name='members'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.asd_screening_form, name='asd_screening_form'),
    path('predict-asd/', views.predict_asd, name='predict_asd'),
]