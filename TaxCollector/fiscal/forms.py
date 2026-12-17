from django import forms
from .models import Recette, TypeImpot, Contribuable


class RecetteForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier une recette
    """
    class Meta:
        model = Recette
        fields = ['contribuable', 'type_impot', 'montant', 'date_paiement', 'reference_paiement', 'observations']
        widgets = {
            'date_paiement': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'contribuable': forms.Select(attrs={'class': 'form-control'}),
            'type_impot': forms.Select(attrs={'class': 'form-control'}),
            'reference_paiement': forms.TextInput(attrs={'class': 'form-control'}),
            'observations': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['contribuable'].queryset = Contribuable.objects.all().order_by('nom_ou_raison_sociale')
        self.fields['type_impot'].queryset = TypeImpot.objects.all().order_by('libelle')
        
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = field.widget.attrs.get('class', '') + ' form-control'


class RecetteSearchForm(forms.Form):
    """
    Formulaire de recherche et filtrage pour les recettes
    """
    contribuable = forms.CharField(
        required=False,
        label="Contribuable",
        help_text="Nom ou identifiant fiscal",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Rechercher...'})
    )
    
    type_impot = forms.ModelChoiceField(
        queryset=TypeImpot.objects.none(),
        required=False,
        label="Type d'impôt",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    montant_min = forms.DecimalField(
        required=False,
        label="Montant minimum (€)",
        widget=forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'})
    )
    
    montant_max = forms.DecimalField(
        required=False,
        label="Montant maximum (€)",
        widget=forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'})
    )
    
    date_debut = forms.DateField(
        required=False,
        label="Date de début",
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )
    
    date_fin = forms.DateField(
        required=False,
        label="Date de fin",
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['type_impot'].queryset = TypeImpot.objects.all().order_by('libelle')


class ContribuableForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier un contribuable
    """
    class Meta:
        model = Contribuable
        fields = ['nom_ou_raison_sociale', 'identifiant_fiscal', 'adresse']
        widgets = {
            'nom_ou_raison_sociale': forms.TextInput(attrs={'class': 'form-control'}),
            'identifiant_fiscal': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = field.widget.attrs.get('class', '') + ' form-control'


class TypeImpotForm(forms.ModelForm):
    """
    Formulaire pour ajouter/modifier un type d'impôt
    """
    class Meta:
        model = TypeImpot
        fields = ['libelle', 'taux_applicable', 'periodicite', 'description']
        widgets = {
            'libelle': forms.TextInput(attrs={'class': 'form-control'}),
            'taux_applicable': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'periodicite': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = field.widget.attrs.get('class', '') + ' form-control'
