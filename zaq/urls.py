from django.urls import path
from .views import p,po,poi,poiu,poiuy

urlpatterns = [
    path('u', p),
    path('uy',po ),
    path('uyt',poi ),
    path('uytr',poiu ),
    path('uytre',poiuy ),
]