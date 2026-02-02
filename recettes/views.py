from django.shortcuts import render, redirect, get_object_or_404
from .models import Recette
from .form import RecetteForm

def accueil(request):
    recettes = Recette.objects.all()
    return render(request, 'recettes/accueil.html',{'recettes': recettes})

def detail_recette (request, recette_id):
    recette = get_object_or_404(Recette, pk=recette_id)
    return render(request, 'recettes/detail.html', {'recette': recette})

def ajouter_recette(request):
    if request.method == 'POST':
        form = RecetteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accueil')
    else:
        form = RecetteForm()
    return render(request, 'recettes/ajouter.html', {'form':form})


