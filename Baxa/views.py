from django.http import HttpResponse

def home(request):
    return HttpResponse("Salom Django")

def baxa(request):
    return HttpResponse("menin atim baxa")

def roberto(request):
    return HttpResponse("menin atim roberto")

def suy(request):
    return HttpResponse("menin atim ronaldo")

def ben(request):
    return HttpResponse("menin atim benzema")