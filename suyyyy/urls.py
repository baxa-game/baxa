from django.urls import path
from .views import q,qa,qaz,qazx,qazxs

urlpatterns = [
    path('s', q),
    path('sx', qa),
    path('sxz', qaz),
    path('sxza', qazx),
    path('sxzaq', qazxs),
]