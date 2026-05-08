from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone


class Contribuable(models.Model):
    """
    Registre des personnes soumises à l'impôt
    """
    nom_ou_raison_sociale = models.CharField(
        max_length=200, 
        verbose_name="Nom ou raison sociale"
    )
    identifiant_fiscal = models.CharField(
        max_length=50, 
        unique=True,
        verbose_name="Identifiant fiscal"
    )
    adresse = models.TextField(
        verbose_name="Adresse"
    )
    date_creation = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de création"
    )
    
    class Meta:
        verbose_name = "Contribuable"
        verbose_name_plural = "Contribuables"
        ordering = ['nom_ou_raison_sociale']
    
    def __str__(self):
        return f"{self.nom_ou_raison_sociale} ({self.identifiant_fiscal})"


class TypeImpot(models.Model):
    """
    Référentiel des différentes taxes existantes
    """
    CHOIX_PERIODICITE = [
        ('MENSUEL', 'Mensuel'),
        ('TRIMESTRIEL', 'Trimestriel'),
        ('ANNUEL', 'Annuel'),
        ('PONCTUEL', 'Ponctuel'),
    ]
    
    libelle = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Libellé"
    )
    taux_applicable = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Taux applicable (%)",
        help_text="Taux en pourcentage"
    )
    periodicite = models.CharField(
        max_length=20,
        choices=CHOIX_PERIODICITE,
        verbose_name="Périodicité"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )
    
    class Meta:
        verbose_name = "Type d'impôt"
        verbose_name_plural = "Types d'impôt"
        ordering = ['libelle']
    
    def __str__(self):
        return f"{self.libelle} ({self.taux_applicable}%)"


class Recette(models.Model):
    """
    Détails du flux financier perçu
    """
    contribuable = models.ForeignKey(
        Contribuable,
        on_delete=models.CASCADE,
        verbose_name="Contribuable"
    )
    type_impot = models.ForeignKey(
        TypeImpot,
        on_delete=models.CASCADE,
        verbose_name="Type d'impôt"
    )
    montant = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Montant perçu (€)"
    )
    date_paiement = models.DateField(
        verbose_name="Date de paiement",
        default=timezone.now
    )
    reference_paiement = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Référence de paiement"
    )
    observations = models.TextField(
        blank=True,
        verbose_name="Observations"
    )
    date_enregistrement = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'enregistrement"
    )
    
    class Meta:
        verbose_name = "Recette"
        verbose_name_plural = "Recettes"
        ordering = ['-date_paiement']
    
    def __str__(self):
        return f"{self.contribuable.nom_ou_raison_sociale} - {self.type_impot.libelle} - {self.montant}€ ({self.date_paiement})"
