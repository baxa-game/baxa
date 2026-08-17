from django.urls import path
from .views import hom,bax,robert,su,be

urlpatterns = [
    path('Bax', hom),
    path('Ba', bax),
    path('robe', robert),
    path('C7', su),
    path('ben', be),
]