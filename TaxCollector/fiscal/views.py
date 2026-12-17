from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum, Count, Q
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.core.paginator import Paginator
from datetime import datetime, timedelta
from .models import Recette, Contribuable, TypeImpot
from .forms import RecetteForm, RecetteSearchForm, ContribuableForm, TypeImpotForm
from .decorators import agent_tresor_required, analyste_fiscal_required, get_user_role, can_manage_contribuables, can_manage_types_impot, can_delete_recette


@login_required
def dashboard(request):
    """
    Tableau de bord principal avec statistiques
    """
    # Statistiques générales
    total_recettes = Recette.objects.aggregate(total=Sum('montant'))['total'] or 0
    nombre_recettes = Recette.objects.count()
    nombre_contribuables = Contribuable.objects.count()
    moyenne_recettes = total_recettes / nombre_recettes if nombre_recettes > 0 else 0
    
    # Statistiques par type d'impôt
    stats_par_type = []
    for type_impot in TypeImpot.objects.all():
        total_type = Recette.objects.filter(type_impot=type_impot).aggregate(total=Sum('montant'))['total'] or 0
        count_type = Recette.objects.filter(type_impot=type_impot).count()
        if count_type > 0:
            stats_par_type.append({
                'type': type_impot,
                'total': total_type,
                'count': count_type,
                'percentage': (total_type / total_recettes * 100) if total_recettes > 0 else 0
            })
    
    # Recettes récentes (30 derniers jours)
    date_limite = datetime.now().date() - timedelta(days=30)
    recettes_recentes = Recette.objects.filter(date_paiement__gte=date_limite).order_by('-date_paiement')[:10]
    
    # Top contribuables (par montant total)
    top_contribuables = Contribuable.objects.annotate(
        total_verse=Sum('recette__montant')
    ).filter(total_verse__gt=0).order_by('-total_verse')[:10]
    
    # Récupérer le rôle de l'utilisateur
    user_role = get_user_role(request.user) if request.user.is_authenticated else None
    
    context = {
        'total_recettes': total_recettes,
        'nombre_recettes': nombre_recettes,
        'nombre_contribuables': nombre_contribuables,
        'moyenne_recettes': moyenne_recettes,
        'stats_par_type': stats_par_type,
        'recettes_recentes': recettes_recentes,
        'top_contribuables': top_contribuables,
        'user_role': user_role,
        'can_manage_contribuables': can_manage_contribuables(request.user) if request.user.is_authenticated else False,
        'can_manage_types_impot': can_manage_types_impot(request.user) if request.user.is_authenticated else False,
        'can_delete_recette': can_delete_recette(request.user) if request.user.is_authenticated else False,
    }
    
    return render(request, 'fiscal/dashboard.html', context)


@login_required
def liste_recettes(request):
    """
    Liste des recettes avec recherche et filtrage
    """
    form = RecetteSearchForm(request.GET)
    recettes = Recette.objects.select_related('contribuable', 'type_impot').order_by('-date_paiement')
    
    # Application des filtres
    if form.is_valid():
        cleaned_data = form.cleaned_data
        
        # Recherche par contribuable
        if cleaned_data.get('contribuable'):
            recettes = recettes.filter(
                Q(contribuable__nom_ou_raison_sociale__icontains=cleaned_data['contribuable']) |
                Q(contribuable__identifiant_fiscal__icontains=cleaned_data['contribuable'])
            )
        
        # Filtre par type d'impôt
        if cleaned_data.get('type_impot'):
            recettes = recettes.filter(type_impot=cleaned_data['type_impot'])
        
        # Filtre par montant minimum
        if cleaned_data.get('montant_min') is not None:
            recettes = recettes.filter(montant__gte=cleaned_data['montant_min'])
        
        # Filtre par montant maximum
        if cleaned_data.get('montant_max') is not None:
            recettes = recettes.filter(montant__lte=cleaned_data['montant_max'])
        
        # Filtre par date de début
        if cleaned_data.get('date_debut'):
            recettes = recettes.filter(date_paiement__gte=cleaned_data['date_debut'])
        
        # Filtre par date de fin
        if cleaned_data.get('date_fin'):
            recettes = recettes.filter(date_paiement__lte=cleaned_data['date_fin'])
    
    # Pagination
    paginator = Paginator(recettes, 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
        'total_recettes': recettes.count(),
        'total_montant': recettes.aggregate(total=Sum('montant'))['total'] or 0,
    }
    
    return render(request, 'fiscal/liste_recettes.html', context)


@analyste_fiscal_required
def ajouter_recette(request):
    """
    Ajouter une nouvelle recette
    """
    if request.method == 'POST':
        form = RecetteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_recettes')
    else:
        form = RecetteForm()
    
    return render(request, 'fiscal/ajouter_recette.html', {'form': form})


@analyste_fiscal_required
def modifier_recette(request, pk):
    """
    Modifier une recette existante
    """
    recette = get_object_or_404(Recette, pk=pk)
    
    if request.method == 'POST':
        form = RecetteForm(request.POST, instance=recette)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_recettes')
    else:
        form = RecetteForm(instance=recette)
    
    return render(request, 'fiscal/modifier_recette.html', {'form': form, 'recette': recette})


@agent_tresor_required
def supprimer_recette(request, pk):
    """
    Supprimer une recette
    """
    recette = get_object_or_404(Recette, pk=pk)
    
    if request.method == 'POST':
        recette.delete()
        return redirect('fiscal:liste_recettes')
    
    return render(request, 'fiscal/supprimer_recette.html', {'recette': recette})


@login_required
def detail_contribuable(request, pk):
    """
    Détails d'un contribuable avec toutes ses recettes
    """
    contribuable = get_object_or_404(Contribuable, pk=pk)
    recettes = Recette.objects.filter(contribuable=contribuable).order_by('-date_paiement')
    
    # Statistiques pour ce contribuable
    stats = recettes.aggregate(
        total_verse=Sum('montant'),
        nombre_versements=Count('id')
    )
    
    # Répartition par type d'impôt
    stats_par_type = []
    for type_impot in TypeImpot.objects.all():
        total_type = recettes.filter(type_impot=type_impot).aggregate(total=Sum('montant'))['total'] or 0
        count_type = recettes.filter(type_impot=type_impot).count()
        total_verse = stats['total_verse'] or 0
        percentage = (total_type / total_verse * 100) if total_verse > 0 else 0
        if count_type > 0:
            stats_par_type.append({
                'type': type_impot,
                'total': total_type,
                'count': count_type,
                'percentage': percentage
            })
    
    context = {
        'contribuable': contribuable,
        'recettes': recettes,
        'stats': stats,
        'stats_par_type': stats_par_type,
    }
    
    return render(request, 'fiscal/detail_contribuable.html', context)


@login_required
def api_stats_recettes(request):
    """
    API pour les statistiques des recettes (pour graphiques).
    Agrégation par mois calendaire, du plus ancien au plus récent
    (12 derniers mois, mois sans recette inclus à 0).
    """
    today = datetime.now().date()
    # Premier jour du mois courant, puis reculer de 11 mois calendaires
    year, month = today.year, today.month
    months = []
    for back in range(11, -1, -1):
        y, m = year, month - back
        while m <= 0:
            m += 12
            y -= 1
        months.append((y, m))
    totals = {
        (row['date_paiement__year'], row['date_paiement__month']): row['total']
        for row in Recette.objects.filter(
            date_paiement__gte=datetime(months[0][0], months[0][1], 1).date()
        ).values('date_paiement__year', 'date_paiement__month').annotate(total=Sum('montant'))
    }
    recettes_mensuelles = [
        {'mois': f'{y:04d}-{m:02d}', 'total': float(totals.get((y, m)) or 0)}
        for (y, m) in months
    ]
    return JsonResponse({'recettes_mensuelles': recettes_mensuelles})


# Vues pour la gestion des contribuables (Agent du Trésor uniquement)
@agent_tresor_required
def liste_contribuables(request):
    """
    Liste des contribuables - Agent du Trésor uniquement
    """
    contribuables = Contribuable.objects.all().order_by('nom_ou_raison_sociale')
    
    # Pagination
    paginator = Paginator(contribuables, 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'total_contribuables': contribuables.count(),
    }
    
    return render(request, 'fiscal/liste_contribuables.html', context)


@agent_tresor_required
def ajouter_contribuable(request):
    """
    Ajouter un nouveau contribuable - Agent du Trésor uniquement
    """
    if request.method == 'POST':
        form = ContribuableForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_contribuables')
    else:
        form = ContribuableForm()
    
    return render(request, 'fiscal/ajouter_contribuable.html', {'form': form})


@agent_tresor_required
def modifier_contribuable(request, pk):
    """
    Modifier un contribuable - Agent du Trésor uniquement
    """
    contribuable = get_object_or_404(Contribuable, pk=pk)
    
    if request.method == 'POST':
        form = ContribuableForm(request.POST, instance=contribuable)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_contribuables')
    else:
        form = ContribuableForm(instance=contribuable)
    
    return render(request, 'fiscal/modifier_contribuable.html', {'form': form, 'contribuable': contribuable})


@agent_tresor_required
def supprimer_contribuable(request, pk):
    """
    Supprimer un contribuable - Agent du Trésor uniquement
    """
    contribuable = get_object_or_404(Contribuable, pk=pk)
    
    if request.method == 'POST':
        contribuable.delete()
        return redirect('fiscal:liste_contribuables')
    
    return render(request, 'fiscal/supprimer_contribuable.html', {'contribuable': contribuable})


# Vues pour la gestion des types d'impôt (Agent du Trésor uniquement)
@agent_tresor_required
def liste_types_impot(request):
    """
    Liste des types d'impôt - Agent du Trésor uniquement
    """
    types_impot = TypeImpot.objects.all().order_by('libelle')
    
    context = {
        'types_impot': types_impot,
        'total_types': types_impot.count(),
    }
    
    return render(request, 'fiscal/liste_types_impot.html', context)


@agent_tresor_required
def ajouter_type_impot(request):
    """
    Ajouter un nouveau type d'impôt - Agent du Trésor uniquement
    """
    if request.method == 'POST':
        form = TypeImpotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_types_impot')
    else:
        form = TypeImpotForm()
    
    return render(request, 'fiscal/ajouter_type_impot.html', {'form': form})


@agent_tresor_required
def modifier_type_impot(request, pk):
    """
    Modifier un type d'impôt - Agent du Trésor uniquement
    """
    type_impot = get_object_or_404(TypeImpot, pk=pk)
    
    if request.method == 'POST':
        form = TypeImpotForm(request.POST, instance=type_impot)
        if form.is_valid():
            form.save()
            return redirect('fiscal:liste_types_impot')
    else:
        form = TypeImpotForm(instance=type_impot)
    
    return render(request, 'fiscal/modifier_type_impot.html', {'form': form, 'type_impot': type_impot})


@agent_tresor_required
def supprimer_type_impot(request, pk):
    """
    Supprimer un type d'impôt - Agent du Trésor uniquement
    """
    type_impot = get_object_or_404(TypeImpot, pk=pk)
    
    if request.method == 'POST':
        type_impot.delete()
        return redirect('fiscal:liste_types_impot')
    
    return render(request, 'fiscal/supprimer_type_impot.html', {'type_impot': type_impot})
