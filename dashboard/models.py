from django.db import models

# Create your models here.

class Dashboard(models.Model):
    pass

# Nombre de ventes
# nombre d'achat
# revenu/profit des ventes
# Coût des achats
# Quantité en stock
# Quantité en commande 
# Nombre de fournisseurs
# Nombre de catégories


# Diagrammes courbes et histogrammes
#Top Selling Stock et Low Quantity Stock.
#L’objectif est de calculer ces indicateurs côté back-end et de les afficher de façon attrayante côté front-end.
#Quantité en stock (Quantity in Hand) : somme de toutes les quantités de produit. Si multi-magasins, faire la somme des quantités sur toutes les entrées
#Quantité à recevoir (To be received) : somme des quantités de toutes les commandes fournisseur en cours (non encore reçues).
#Ventes (7 derniers jours) : si on a un modèle Sale (voir remarque ci-dessous), calculer le nombre d’unités vendues sur les 7 derniers jours (filtrer par date) et le revenu généré (somme selling_price * quantity).

# Coût des ventes sur 7j : somme buying_price * quantity pour ces ventes, afin de calculer 
# le profit = revenu – coût. Si on n’a pas stocké selling_price et buying_price dans Sale, 
# on peut relationner Sale avec Product et utiliser les prix actuels,
# mais il vaut mieux enregistrer les prix au moment de la vente dans la table Sale pour exactitude

#Achats (7 derniers jours) : nombre de commandes fournisseur passées sur les 7 derniers jours
#Commandes en retard : éventuellement, nombre de commandes dont la date prévue est passée et pas encore livrées
#Commandes retournées : nombre de commandes marquées Returned
#Produits en rupture (Low/Out of stock) : on peut compter combien de produits ont leur quantité <= threshold (faible stock) et combien sont à 0 (rupture).
#Ces chiffres peuvent être affichés dans la carte Low Stocks du dashboard.