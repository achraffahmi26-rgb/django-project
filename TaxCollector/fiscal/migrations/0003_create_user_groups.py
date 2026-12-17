# Generated migration for creating user groups and permissions

from django.db import migrations


def create_groups_and_permissions(apps, schema_editor):
    """
    Créer les groupes Agent du Trésor et Analyste Fiscal avec leurs permissions respectives
    """
    # Historical models: on a fresh DB, post_migrate has not created
    # ContentType/Permission rows yet, so .get() raised DoesNotExist and
    # `manage.py migrate` failed from scratch. get_or_create them instead.
    Permission = apps.get_model('auth', 'Permission')
    Group = apps.get_model('auth', 'Group')
    ContentType = apps.get_model('contenttypes', 'ContentType')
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
    contribuable_content_type = ContentType.objects.get_or_create(app_label='fiscal', model='contribuable')[0]
    agent_permissions.extend([
        Permission.objects.get_or_create(codename='add_contribuable', content_type=contribuable_content_type, defaults={'name': 'Can add_contribuable'})[0],
        Permission.objects.get_or_create(codename='change_contribuable', content_type=contribuable_content_type, defaults={'name': 'Can change_contribuable'})[0],
        Permission.objects.get_or_create(codename='delete_contribuable', content_type=contribuable_content_type, defaults={'name': 'Can delete_contribuable'})[0],
        Permission.objects.get_or_create(codename='view_contribuable', content_type=contribuable_content_type, defaults={'name': 'Can view_contribuable'})[0],
    ])
    
    # Permissions sur TypeImpot
    typeimpot_content_type = ContentType.objects.get_or_create(app_label='fiscal', model='typeimpot')[0]
    agent_permissions.extend([
        Permission.objects.get_or_create(codename='add_typeimpot', content_type=typeimpot_content_type, defaults={'name': 'Can add_typeimpot'})[0],
        Permission.objects.get_or_create(codename='change_typeimpot', content_type=typeimpot_content_type, defaults={'name': 'Can change_typeimpot'})[0],
        Permission.objects.get_or_create(codename='delete_typeimpot', content_type=typeimpot_content_type, defaults={'name': 'Can delete_typeimpot'})[0],
        Permission.objects.get_or_create(codename='view_typeimpot', content_type=typeimpot_content_type, defaults={'name': 'Can view_typeimpot'})[0],
    ])
    
    # Permissions sur Recette
    recette_content_type = ContentType.objects.get_or_create(app_label='fiscal', model='recette')[0]
    agent_permissions.extend([
        Permission.objects.get_or_create(codename='add_recette', content_type=recette_content_type, defaults={'name': 'Can add_recette'})[0],
        Permission.objects.get_or_create(codename='change_recette', content_type=recette_content_type, defaults={'name': 'Can change_recette'})[0],
        Permission.objects.get_or_create(codename='delete_recette', content_type=recette_content_type, defaults={'name': 'Can delete_recette'})[0],
        Permission.objects.get_or_create(codename='view_recette', content_type=recette_content_type, defaults={'name': 'Can view_recette'})[0],
    ])
    
    # Ajouter toutes les permissions au groupe Agent du Trésor
    agent_group.permissions.set(agent_permissions)
    
    # Permissions pour Analyste Fiscal (limitées - consultation et ajout uniquement)
    analyste_permissions = []
    
    # Permissions sur Contribuable (consultation uniquement)
    analyste_permissions.append(
        Permission.objects.get_or_create(codename='view_contribuable', content_type=contribuable_content_type, defaults={'name': 'Can view_contribuable'})[0]
    )
    
    # Permissions sur TypeImpot (consultation uniquement)
    analyste_permissions.append(
        Permission.objects.get_or_create(codename='view_typeimpot', content_type=typeimpot_content_type, defaults={'name': 'Can view_typeimpot'})[0]
    )
    
    # Permissions sur Recette (consultation et ajout uniquement)
    analyste_permissions.extend([
        Permission.objects.get_or_create(codename='add_recette', content_type=recette_content_type, defaults={'name': 'Can add_recette'})[0],
        Permission.objects.get_or_create(codename='change_recette', content_type=recette_content_type, defaults={'name': 'Can change_recette'})[0],
        Permission.objects.get_or_create(codename='view_recette', content_type=recette_content_type, defaults={'name': 'Can view_recette'})[0],
    ])
    
    # Ajouter les permissions limitées au groupe Analyste Fiscal
    analyste_group.permissions.set(analyste_permissions)


class Migration(migrations.Migration):

    dependencies = [
        ('fiscal', '0002_initial_data'),
        ('auth', '0012_alter_user_first_name_max_length'),
        ('contenttypes', '0002_remove_content_type_name'),
    ]

    operations = [
        migrations.RunPython(create_groups_and_permissions),
    ]
