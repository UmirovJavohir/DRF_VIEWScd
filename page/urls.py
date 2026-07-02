from django.urls import path
from page import views
from page.page_views import rent
from rest_framework.generics import CreateAPIView

from page.page_views.fifa import get_fifa, post_fifa, retrieve_fifa, update_fifa, delete_fifa
from page.page_views.fifa_api import FIFAAPIView

urlpatterns=[
    path('list/',views.CarListAPIView.as_view(),name='list'),
    path('create/',views.CarCreateAPIView.as_view(),name='create'),
    path('retrieve/<int:pk>',views.CarRetrieveAPIView.as_view(),name='retrieve'),
    path('update/<int:pk>',views.CarRetrieveUpdateAPIView.as_view(),name='update'),
    path('destroy/<int:pk>',views.CarRetrieveDestroyAPIView.as_view(),name='destroy'),

    #RENT CRUD
    path('list/rent/',rent.RentListAPIView.as_view(),name='list'),
    path('create/rent/',rent.RentCreateAPIView.as_view(),name='create'),


    # fifa crud
    path('fifa/',get_fifa),
    path('fifa/post/', post_fifa),
    path('fifa/detail/<int:pk>/', retrieve_fifa),
    path('fifa/update/<int:pk>/', update_fifa),
    path('fifa/delete/<int:pk>/', delete_fifa),

    # fifa api view crud
    path('apiview/',FIFAAPIView.as_view()),
    path('apiview/<int:pk>/',FIFAAPIView.as_view()),

]