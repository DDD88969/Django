from django.urls import path

from .views import animal_detail_view, animal_list_view
from . import views
app_name = "animals"

urlpatterns = [
    path("", animal_list_view, name="list"),
    path("animal/<int:pk>/", animal_detail_view, name="detail"),
    path('statistics/', views.statistics_view, name='statistics'),
]


