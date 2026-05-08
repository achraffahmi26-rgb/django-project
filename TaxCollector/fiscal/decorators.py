from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import redirect
from functools import wraps


def agent_tresor_required(view_func):
    """
    Décorateur pour restreindre l'accès aux Agents du Trésor uniquement
    """
    @login_required
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.groups.filter(name='Agent du Trésor').exists() or request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        return redirect('fiscal:dashboard')
    return _wrapped_view


def analyste_fiscal_required(view_func):
    """
    Décorateur pour restreindre l'accès aux Analystes Fiscaux et Agents du Trésor
    """
    @login_required
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if (request.user.groups.filter(name='Analyste Fiscal').exists() or 
            request.user.groups.filter(name='Agent du Trésor').exists() or 
            request.user.is_superuser):
            return view_func(request, *args, **kwargs)
        return redirect('fiscal:dashboard')
    return _wrapped_view


class AgentTresorRequiredMixin(UserPassesTestMixin):
    """
    Mixin pour les vues basées sur les classes - accès Agent du Trésor uniquement
    """
    def test_func(self):
        return (self.request.user.groups.filter(name='Agent du Trésor').exists() or 
                self.request.user.is_superuser)


class AnalysteFiscalRequiredMixin(UserPassesTestMixin):
    """
    Mixin pour les vues basées sur les classes - accès Analyste Fiscal et Agent du Trésor
    """
    def test_func(self):
        return (self.request.user.groups.filter(name='Analyste Fiscal').exists() or 
                self.request.user.groups.filter(name='Agent du Trésor').exists() or 
                self.request.user.is_superuser)


def get_user_role(user):
    """
    Retourne le rôle de l'utilisateur
    """
    if user.is_superuser:
        return 'Super Admin'
    elif user.groups.filter(name='Agent du Trésor').exists():
        return 'Agent du Trésor'
    elif user.groups.filter(name='Analyste Fiscal').exists():
        return 'Analyste Fiscal'
    else:
        return 'Utilisateur'


def can_manage_contribuables(user):
    """
    Vérifie si l'utilisateur peut gérer les contribuables
    """
    return user.groups.filter(name='Agent du Trésor').exists() or user.is_superuser


def can_manage_types_impot(user):
    """
    Vérifie si l'utilisateur peut gérer les types d'impôt
    """
    return user.groups.filter(name='Agent du Trésor').exists() or user.is_superuser


def can_delete_recette(user):
    """
    Vérifie si l'utilisateur peut supprimer des recettes
    """
    return user.groups.filter(name='Agent du Trésor').exists() or user.is_superuser
