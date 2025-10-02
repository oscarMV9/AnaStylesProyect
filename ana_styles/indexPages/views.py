from django.shortcuts import render

def indexPages(request):
    return render(request, 'inicio.html')
