"""Outils communs aux graphiques du notebook d'analyse."""
from pathlib import Path

from matplotlib.ticker import FuncFormatter


def enregistrer_figure(figure, nom_fichier, dossier="../figures"):
    """Enregistre la figure en PNG dans le dossier figures/ et renvoie son chemin.

    Le chemin par défaut est relatif au dossier notebooks/, d'où les notebooks s'exécutent.
    """
    dossier_figures = Path(dossier)
    dossier_figures.mkdir(exist_ok=True)
    chemin_figure = dossier_figures / f"{nom_fichier}.png"
    figure.savefig(chemin_figure, dpi=150, bbox_inches="tight")
    return chemin_figure


def formater_livres(valeur, position=None):
    """Affiche un montant en livres sterling de façon lisible : 1,2 M£, 350 k£, 80 £."""
    if abs(valeur) >= 1_000_000:
        return f"{valeur / 1_000_000:.1f} M£".replace(".", ",")
    if abs(valeur) >= 1_000:
        return f"{valeur / 1_000:.0f} k£"
    return f"{valeur:.0f} £"


# À passer à ax.xaxis.set_major_formatter(...) ou ax.yaxis.set_major_formatter(...)
formateur_livres = FuncFormatter(formater_livres)
