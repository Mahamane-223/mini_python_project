"""Chargement typé du fichier brut Online Retail II."""
import pandas as pd


def charger_ventes_brutes(chemin_fichier):
    """Lit le CSV brut avec les bons types, sans supprimer aucune ligne.

    - InvoiceDate en date, pour les regroupements par mois et par année ;
    - Invoice, StockCode et Customer ID en texte : ce sont des identifiants ;
    - Customer ID perd le suffixe ".0" ajouté par l'export.
    """
    ventes = pd.read_csv(
        chemin_fichier,
        dtype={"Invoice": str, "StockCode": str, "Customer ID": str},
        parse_dates=["InvoiceDate"],
    )
    ventes["Customer ID"] = ventes["Customer ID"].str.removesuffix(".0")
    return ventes
