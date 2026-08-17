from django.urls import path
from .views import home,baxa,roberto,suy,ben

urlpatterns = [
    path('Baxa', home),
    path('Bax', baxa),
    path('rober', roberto),
    path('CR7', suy),
    path('ben9', ben),
]
