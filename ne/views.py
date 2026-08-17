from django.http import HttpResponse

def hom(request):
    return HttpResponse("helo world")

def bax(request):
    return HttpResponse("men 13 jastaman")

def robert(request):
    return HttpResponse("men 23 jastaman")

def su(request):
    return HttpResponse("men 34 jastaman")

def be(request):
    return HttpResponse("men 45 jastaman")