from .decorators import get_user_role, can_manage_contribuables, can_manage_types_impot, can_delete_recette


def user_role(request):
    """Rôle et droits de l'utilisateur, disponibles dans tous les templates."""
    if not request.user.is_authenticated:
        return {'user_role': None, 'can_manage_contribuables': False,
                'can_manage_types_impot': False, 'can_delete_recette': False}
    return {
        'user_role': get_user_role(request.user),
        'can_manage_contribuables': can_manage_contribuables(request.user),
        'can_manage_types_impot': can_manage_types_impot(request.user),
        'can_delete_recette': can_delete_recette(request.user),
    }
