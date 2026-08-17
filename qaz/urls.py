from django.urls import path
from .views import e,er,ert,erty,ertyu

urlpatterns = [
    path('u', e),
    path('uy', er),
    path('uyt', ert),
    path('uytr', erty),
    path('uytre', ertyu),
]