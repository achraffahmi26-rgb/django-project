# Generated migration for creating user groups and permissions

from django.db import migrations
from django.contrib.auth.models import Permission, Group
from django.contrib.contenttypes.models import ContentType


def create_groups_and_permissions(apps, schema_editor):
    """
    Créer les groupes Agent du Trésor et Analyste Fiscal avec leurs permissions respectives
    """
    # Récupérer les modèles
    Contribuable = apps.get_model('fiscal', 'Contribuable')
    TypeImpot = apps.get_model('fiscal', 'TypeImpot')
    Recette = apps.get_model('fiscal', 'Recette')
    
    # Créer le groupe Agent du Trésor (accès complet)
    agent_group, created = Group.objects.get_or_create(name='Agent du Trésor')
    
    # Créer le groupe Analyste Fiscal (accès limité)
    analyste_group, created = Group.objects.get_or_create(name='Analyste Fiscal')
    
    # Permissions pour Agent du Trésor (toutes les permissions)
    agent_permissions = []
    
    # Permissions sur Contribuable
    contribuable_content_type = ContentType.objects.get_for_model(Contribuable)
    agent_permissions.extend([
        Permission.objects.get(codename='add_contribuable', content_type=contribuable_content_type),
        Permission.objects.get(codename='change_contribuable', content_type=contribuable_content_type),
        Permission.objects.get(codename='delete_contribuable', content_type=contribuable_content_type),
        Permission.objects.get(codename='view_contribuable', content_type=contribuable_content_type),
    ])
    
    # Permissions sur TypeImpot
    typeimpot_content_type = ContentType.objects.get_for_model(TypeImpot)
    agent_permissions.extend([
        Permission.objects.get(codename='add_typeimpot', content_type=typeimpot_content_type),
        Permission.objects.get(codename='change_typeimpot', content_type=typeimpot_content_type),
        Permission.objects.get(codename='delete_typeimpot', content_type=typeimpot_content_type),
        Permission.objects.get(codename='view_typeimpot', content_type=typeimpot_content_type),
    ])
    
    # Permissions sur Recette
    recette_content_type = ContentType.objects.get_for_model(Recette)
    agent_permissions.extend([
        Permission.objects.get(codename='add_recette', content_type=recette_content_type),
        Permission.objects.get(codename='change_recette', content_type=recette_content_type),
        Permission.objects.get(codename='delete_recette', content_type=recette_content_type),
        Permission.objects.get(codename='view_recette', content_type=recette_content_type),
    ])
    
    # Ajouter toutes les permissions au groupe Agent du Trésor
    agent_group.permissions.set(agent_permissions)
    
    # Permissions pour Analyste Fiscal (limitées - consultation et ajout uniquement)
    analyste_permissions = []
    
    # Permissions sur Contribuable (consultation uniquement)
    analyste_permissions.append(
        Permission.objects.get(codename='view_contribuable', content_type=contribuable_content_type)
    )
    
    # Permissions sur TypeImpot (consultation uniquement)
    analyste_permissions.append(
        Permission.objects.get(codename='view_typeimpot', content_type=typeimpot_content_type)
    )
    
    # Permissions sur Recette (consultation et ajout uniquement)
    analyste_permissions.extend([
        Permission.objects.get(codename='add_recette', content_type=recette_content_type),
        Permission.objects.get(codename='change_recette', content_type=recette_content_type),
        Permission.objects.get(codename='view_recette', content_type=recette_content_type),
    ])
    
    # Ajouter les permissions limitées au groupe Analyste Fiscal
    analyste_group.permissions.set(analyste_permissions)


class Migration(migrations.Migration):

    dependencies = [
        ('fiscal', '0002_initial_data'),
    ]

    operations = [
        migrations.RunPython(create_groups_and_permissions),
    ]
