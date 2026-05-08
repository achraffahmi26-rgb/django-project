# Generated migration for initial data

from django.db import migrations

def create_initial_types_impot(apps, schema_editor):
    TypeImpot = apps.get_model('fiscal', 'TypeImpot')
    
    types_impot = [
        {
            'libelle': 'Impôt sur le revenu',
            'taux_applicable': 0.00,
            'periodicite': 'ANNUEL',
            'description': 'Impôt prélevé sur les revenus des personnes physiques'
        },
        {
            'libelle': 'TVA - Taxe sur la valeur ajoutée',
            'taux_applicable': 20.00,
            'periodicite': 'TRIMESTRIEL',
            'description': 'Taxe sur la consommation des biens et services'
        },
        {
            'libelle': 'Taxe foncière',
            'taux_applicable': 0.00,
            'periodicite': 'ANNUEL',
            'description': 'Impôt sur la propriété immobilière'
        },
        {
            'libelle': 'Impôt sur les sociétés',
            'taux_applicable': 25.00,
            'periodicite': 'ANNUEL',
            'description': 'Impôt sur les bénéfices des entreprises'
        },
        {
            'libelle': 'Contribution sociale généralisée',
            'taux_applicable': 9.20,
            'periodicite': 'MENSUEL',
            'description': 'Contribution destinée au financement de la protection sociale'
        }
    ]
    
    for type_data in types_impot:
        TypeImpot.objects.create(**type_data)

def create_sample_contribuables(apps, schema_editor):
    Contribuable = apps.get_model('fiscal', 'Contribuable')
    
    contribuables = [
        {
            'nom_ou_raison_sociale': 'Martin Jean',
            'identifiant_fiscal': 'FR00123456789',
            'adresse': '15 Rue de la République\n75001 Paris\nFrance'
        },
        {
            'nom_ou_raison_sociale': 'SARL Dupont & Fils',
            'identifiant_fiscal': 'FR00987654321',
            'adresse': '123 Avenue des Champs-Élysées\n75008 Paris\nFrance'
        },
        {
            'nom_ou_raison_sociale': 'Durand Marie',
            'identifiant_fiscal': 'FR00567891234',
            'adresse': '7 Place de la Concorde\n75008 Paris\nFrance'
        },
        {
            'nom_ou_raison_sociale': 'EURL TechnoPlus',
            'identifiant_fiscal': 'FR00345678901',
            'adresse': '45 Boulevard Haussmann\n75009 Paris\nFrance'
        },
        {
            'nom_ou_raison_sociale': 'Bernard Pierre',
            'identifiant_fiscal': 'FR00789012345',
            'adresse': '22 Rue du Faubourg Saint-Honoré\n75008 Paris\nFrance'
        }
    ]
    
    for contribuable_data in contribuables:
        Contribuable.objects.create(**contribuable_data)

class Migration(migrations.Migration):

    dependencies = [
        ('fiscal', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_types_impot),
        migrations.RunPython(create_sample_contribuables),
    ]
