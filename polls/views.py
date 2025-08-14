from django.http import HttpResponse

def index(request):
    return HttpResponse("Hola a todos. Estás en el índice de encuestas")
