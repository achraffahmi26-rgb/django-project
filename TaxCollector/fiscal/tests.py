from decimal import Decimal
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Contribuable, Recette, TypeImpot


class AccessAndStatsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_superuser('demo', password='demo-pass-123')
        cls.contrib = Contribuable.objects.create(
            nom_ou_raison_sociale='Sans Recette', identifiant_fiscal='DEMO-001', adresse='Casablanca')
        cls.type_impot = TypeImpot.objects.first()

    def test_anonymous_redirected_to_login(self):
        for url in [reverse('fiscal:dashboard'), reverse('fiscal:liste_recettes'),
                    reverse('fiscal:api_stats_recettes'),
                    reverse('fiscal:detail_contribuable', args=[self.contrib.pk])]:
            self.assertEqual(self.client.get(url).status_code, 302, url)

    def test_detail_contribuable_sans_recette(self):
        self.client.force_login(self.user)
        r = self.client.get(reverse('fiscal:detail_contribuable', args=[self.contrib.pk]))
        self.assertEqual(r.status_code, 200)

    def test_api_stats_12_mois_calendaires_ordonnes(self):
        Recette.objects.create(contribuable=self.contrib, type_impot=self.type_impot,
                               montant=Decimal('1000.00'))
        self.client.force_login(self.user)
        data = self.client.get(reverse('fiscal:api_stats_recettes')).json()['recettes_mensuelles']
        self.assertEqual(len(data), 12)
        self.assertEqual([d['mois'] for d in data], sorted(d['mois'] for d in data))
        self.assertEqual(data[-1]['total'], 1000.0)

    def test_filtre_montant_max_zero(self):
        self.client.force_login(self.user)
        r = self.client.get(reverse('fiscal:liste_recettes'), {'montant_max': '0'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context['total_recettes'], 0)
