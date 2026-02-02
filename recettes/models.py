from django.db import models

class Recette (models.Model):
    montant = models.IntegerField()
    immatriculation = models.CharField(max_length=20)
    nom_chauffeur = models.CharField(max_length=100)
    note = models.TextField(blank=True, null=True)
    date_recette = models.DateField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_mise_a_jour = models.DateTimeField(auto_now=True)

    def __str__(self):                                                 #représentation de l'objet   Tri par ordre décroissante
        return f"Recette {self.immatriculation} - {self.date_recette}"
    class Meta :                                                       #configuration du modèle
        ordering = ['-date_recette']                                      #tri par ordre décroissante
