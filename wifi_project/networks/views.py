from django.shortcuts import render

def home(request):
    return render(request, 'networks/home.html')

def references(request):
    return render(request, 'networks/references.html')

def bands(request):
    return render(request, 'networks/bands.html')

def technologies(request):
    return render(request, 'networks/technologies.html')

def legislativa(request):
    return render(request, 'networks/legislativa.html')

def moj_nazor(request):
    return render(request, 'networks/moj_nazor.html')