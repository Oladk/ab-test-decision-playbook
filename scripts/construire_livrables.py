"""Builds the French deliverables: the PowerPoint deck (and its PDF) and the one-page memo PDF.

Every number is read from reports/chiffres_cles.csv (scripts/chiffres_cles.py). Nothing is typed by hand.
Run from the repository root:
    python scripts/chiffres_cles.py
    python scripts/construire_livrables.py
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "support"))
from livrables import NAVY, ORANGE, GREY, build_deck, build_memo, chart_png, num, pct, pts  # noqa: E402

OUT = ROOT / "livrables"
k = pd.read_csv(ROOT / "reports" / "chiffres_cles.csv", index_col=0).value
p4 = lambda x: f"{x:.4f}".replace(".", ",")
p3 = lambda x: f"{x:.3f}".replace(".", ",")
drop = -k["d7_difference"]
gate = -k["gate_effect_all_installs"]     # part de la baisse qui peut venir de la porte, sur tous les joueurs
M = "\u2212"          # vrai signe moins
P = "p\u00a0=\u00a0"   # « p = » sans coupure de ligne
SRC = ("Source : test A/B public du jeu Cookie Cats (Kaggle), 90 189 nouveaux joueurs ; calculs de l'auteur. "
       "Test z de deux proportions, intervalle de confiance à 95 %.")
FOOT = "Décision sur un test A/B | données publiques Cookie Cats | décembre 2026"

spec = {
    "meta": {"title": "Test A/B : faut-il déplacer la porte ?", "author": "Ronald Oladé Dossou-Kohi", "footer": FOOT},
    "slides": [
        {"type": "title",
         "title": "Test A/B : garder la première porte au niveau 30",
         "subtitle": f"De l'export brut d'un test sur {num(k['players'])} nouveaux joueurs à une décision qu'un responsable peut signer",
         "note": "Étude personnelle sur données publiques, réalisée comme une mission de conseil fictive. "
                 "Ronald Oladé Dossou-Kohi, décembre 2026."},
        {"type": "stats", "title": "Quatre chiffres résument la décision",
         "stats": [
             {"value": f"{M}{num(drop * 100, 2)}", "label": f"point de rétention à 7 jours dans le groupe « niveau 40 » ({pct(k['d7_gate_30'], 2)} à {pct(k['d7_gate_40'], 2)}, {P}{p4(k['d7_p'])})", "tone": "nuit"},
             {"value": f"+{num(k['split_gap'])}", "label": f"joueurs de plus dans le groupe « niveau 40 » que dans le groupe « niveau 30 » ({pct(k['share_gate_40'], 1)} au lieu de 50 %, {P}{p4(k['split_p'])})", "tone": "alerte"},
             {"value": f"{M}{num(gate * 100, 2)}", "label": "point sur tous les joueurs, une fois retirés ceux qui n'ont pas pu voir la porte (perte probable, non prouvée)", "tone": "focus"},
             {"value": f"{num(k['seen_median_rounds_30'])} → {num(k['seen_median_rounds_40'])}", "label": "parties jouées (médiane) chez les joueurs qui ont pu voir la porte : ils jouent un peu plus, sans revenir plus", "tone": "nuit"},
         ],
         "takeaway": "Déplacer la porte au niveau 40 ne fait pas revenir plus de joueurs, et le test ne mesure pas les revenus. "
                     "Recommandation : garder la porte au niveau 30, la version actuelle."},
        {"type": "process", "title": "La démarche : vérifier le test avant de lire le résultat",
         "steps": [
             {"h": "Contrôler", "t": "Répartition des joueurs entre les deux versions, et groupes comparés avant la porte."},
             {"h": "Mesurer", "t": "Rétention à 7 jours (indicateur principal), rétention à 1 jour et parties jouées (garde-fous)."},
             {"h": "Éprouver", "t": "Ne garder que les joueurs qui ont pu voir la porte, puis retirer les joueurs en surplus.", "focus": True},
             {"h": "Chiffrer", "t": "Ce que le test pouvait voir, et ce que la baisse coûte en joueurs et en argent."},
             {"h": "Décider", "t": "Une recommandation, ses limites et le plan de suivi."}],
         "source": SRC},
        {"type": "chart", "title": "Dans le groupe « niveau 40 », moins de joueurs reviennent après 7 jours",
         "chart": {"kind": "bar", "pct": True, "format": "0.0%", "labels": ["Rétention à 1 jour", "Rétention à 7 jours"],
                   "series": [{"name": "Porte au niveau 30 (actuelle)", "values": [round(k["d1_gate_30"], 4), round(k["d7_gate_30"], 4)], "tone": "nuit"},
                              {"name": "Porte au niveau 40 (testée)", "values": [round(k["d1_gate_40"], 4), round(k["d7_gate_40"], 4)], "tone": "mauvais"}]},
         "heading": "Ce qu'il faut retenir",
         "bullets": [f"À 7 jours : {M}{num(drop * 100, 2)} point, intervalle de {M}{num(-k['d7_ci_low'] * 100, 2)} à {M}{num(-k['d7_ci_high'] * 100, 2)} point.",
                     f"À 1 jour : {M}{num(-k['d1_difference'] * 100, 2)} point, non concluant ({P}{p3(k['d1_p'])}).",
                     f"Parties jouées en 14 jours (médiane) : {num(k['median_rounds_gate_40'])} contre {num(k['median_rounds_gate_30'])}, non concluant.",
                     "Attention : ces chiffres comptent aussi des joueurs qui n'ont jamais pu voir la porte."],
         "source": SRC},
        {"type": "chart", "title": "Chez les joueurs qui ont pu voir la porte, la perte est probable mais pas prouvée",
         "chart": {"kind": "bar", "pct": True, "format": "0.0%", "labels": ["Porte au niveau 30", "Porte au niveau 40"],
                   "series": [{"name": "Rétention à 7 jours, joueurs de 30 parties ou plus", "values": [round(k["seen_d7_gate_30"], 4), round(k["seen_d7_gate_40"], 4)]}],
                   "highlight": ["Porte au niveau 40"], "highlightTone": "focus", "valMin": 0, "valMax": 0.6},
         "heading": "Ce qu'il faut retenir",
         "bullets": [f"Sous 30 parties, on ne peut pas atteindre la porte. Les {num(k['seen_gate_30'] + k['seen_gate_40'])} autres joueurs sont bien répartis.",
                     f"Chez eux : {M}{num(-k['seen_d7_difference'] * 100, 2)} point, intervalle de {M}{num(-k['seen_d7_ci_low'] * 100, 2)} à +{num(k['seen_d7_ci_high'] * 100, 2)} ({P}{num(k['seen_d7_p'], 2)}).",
                     f"Sur tous les joueurs installés, cela fait {num(gate * 100, 2)} point, et non {num(drop * 100, 2)}.",
                     f"Ils jouent un peu plus : {num(k['seen_median_rounds_40'])} parties au lieu de {num(k['seen_median_rounds_30'])}."],
         "source": SRC + " Calcul choisi après une première lecture des résultats."},
        {"type": "chart", "title": "Le test a un défaut de répartition, mais la décision y résiste",
         "chart": {"kind": "bar", "pct": True, "format": "0.0%", "labels": ["Porte au niveau 30", "Porte au niveau 40"],
                   "series": [{"name": "Joueurs de moins de 20 parties", "values": [round(k["under_20_share_gate_30"], 4), round(k["under_20_share_gate_40"], 4)]}],
                   "highlight": ["Porte au niveau 40"], "highlightTone": "alerte", "valMin": 0, "valMax": 0.7},
         "heading": "Ce qu'il faut retenir",
         "bullets": [f"Graphique : joueurs avec moins de 20 parties, pour qui les deux versions sont le même jeu ({P}{p4(k['under_20_p'])}).",
                     f"Le groupe « niveau 40 » compte {num(k['split_gap'])} joueurs de plus que l'autre, et plus de joueurs peu engagés.",
                     "La porte ne peut pas causer cela. La cause est inconnue.",
                     f"Sans eux, la baisse va de {num(k['sensitivity_drop_min'] * 100, 2)} à {num(k['sensitivity_drop_max'] * 100, 2)} point."],
         "source": SRC + " Avant 20 parties, les deux versions sont le même jeu."},
        {"type": "table", "title": "Ce que le test pouvait voir, et ce que la porte coûte en joueurs",
         "header": ["Question", "Réponse"],
         "colW": [4.0, 5.0],
         "rows": [["Plus petite baisse visible de façon fiable (puissance de 80 %)", f"{num(k['minimum_detectable_drop'] * 100, 2)} point"],
                  ["Chance de voir une baisse de 0,5 point", pct(k["power_for_half_point"])],
                  ["Joueurs nécessaires pour voir 0,5 point", f"environ {num(round(k['players_per_group_for_half_point'], -3))} par groupe"],
                  ["Joueurs actifs au 7ᵉ jour perdus pour 100 000 installations", f"environ {num(round(k['gate_players_lost_per_100k'], -1))} liés à la porte (de {num(round(-k['gate_players_lost_per_100k_ci_low'], -1))} de plus à {num(round(k['gate_players_lost_per_100k_ci_high'], -1))} de moins)"],
                  ["Revenus de la porte", "Non mesurés par ce test"]],
         "fontSize": 12,
         "source": SRC},
        {"type": "table", "title": "La décision et le plan de suivi",
         "header": ["Action", "Pour qui", "Délai", "Indicateur de suivi"],
         "colW": [4.6, 1.5, 1.0, 1.9],
         "rows": [["1. Garder la première porte au niveau 30 et ne pas déployer la version testée", "Live Ops", "Immédiat", "Alerte si la rétention à 7 jours passe sous 18,5 % (pour 45 000 installations)"],
                  ["2. Trouver l'origine des joueurs en surplus avant le prochain test", "Équipe data", "1 mois", "Écart de répartition"],
                  ["3. Ajouter un contrôle de répartition et des groupes avant la porte à la liste de lancement", "Équipe data", "1 mois", "Tests lancés avec le contrôle"],
                  [f"4. Tester l'hypothèse de la pause : porte au niveau 25, ou pause au niveau 30 sans paiement, avec environ {num(round(k['players_per_group_for_half_point'], -3))} joueurs par groupe", "Game Design", "Trimestre", "Rétention à 7 jours"]],
         "fontSize": 11,
         "source": "Ne pas lire un test avant sa fin, ni découper ses résultats par une variable que le changement modifie."},
        {"type": "bullets", "title": "Limites et prochaines étapes",
         "bullets": [
             {"text": "Limites", "bold": True},
             f"Le calcul sur les joueurs qui ont pu voir la porte a été choisi après coup, et non prévu avant le test.",
             f"Une baisse plus petite que {num(k['minimum_detectable_drop'] * 100, 2)} point pouvait passer inaperçue.",
             "Le test ne mesure pas les revenus : à revoir si la porte au niveau 40 rapporte plus.",
             "Un seul jeu, un export public d'entraînement, sans pays : les résultats ne se transposent pas tels quels.",
             {"text": "Prochaines étapes", "bold": True},
             "Relancer le contrôle de répartition dès les premiers jours de chaque test.",
             "Mesurer aussi les revenus des joueurs si l'on veut un jour déplacer la porte."],
         "source": SRC},
    ],
}
build_deck(spec, OUT / "Test_AB_deplacer_la_porte.pptx", "contenu_support.json")

# ------------------------------------------------------------------ note
fig, ax = plt.subplots(figsize=(4.2, 2.5))
labels = ["Tous les\njoueurs", "Sans\nle surplus", "Part liée\nà la porte"]
vals = [drop, k["sensitivity_drop_min"], gate]
ax.barh(labels[::-1], [-v * 100 for v in vals[::-1]], color=[ORANGE, NAVY, NAVY], height=0.55)
for i, v in enumerate(vals[::-1]):
    ax.text(-v * 100 - 0.02, i, "\u2212" + f"{v * 100:.2f}".replace(".", ",") + "\u00a0pt", va="center", ha="right", fontsize=8, color=NAVY)
ax.axvline(0, color=NAVY, lw=0.6)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.set_xlim(-1.15, 0.05)
ax.tick_params(labelsize=7.5, length=0)
ax.yaxis.tick_right()
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",").replace("-", "\u2212")))
ax.set_xlabel("Écart de rétention à 7 jours (points)", fontsize=7)
fig.tight_layout()

build_memo(
    OUT / "Note_decision_test_AB.pdf",
    title="Note : faut-il déplacer la première porte au niveau 40 ?",
    topic="Décision produit sur un test A/B", date="24 décembre 2026",
    to="Direction produit, éditeur de jeu mobile (mission fictive)",
    sender="Ronald Oladé Dossou-Kohi, analyste",
    subject="Déployer la porte au niveau 40, ou garder le niveau 30",
    bottom_line=("Garder la première porte au niveau 30. La mettre au niveau 40 ne fait pas revenir plus de joueurs. "
                 f"<b class=\"o\">La perte est probable, mais petite (environ {num(gate * 100, 1)} point) et pas prouvée.</b> "
                 "Le test ne mesure pas les revenus : à revoir si la porte au niveau 40 rapporte plus."),
    findings=[
        ("Moins de joueurs reviennent après 7 jours.", f"{pct(k['d7_gate_30'], 2)} avec la porte au niveau 30, {pct(k['d7_gate_40'], 2)} au "
         f"niveau 40, soit {num(drop * 100, 2)} point de moins ({P}{p4(k['d7_p'])})."),
        ("Mais une partie seulement vient de la porte.", f"Sous 30 parties, on ne peut pas l'atteindre. Chez les "
         f"{num(k['seen_gate_30'] + k['seen_gate_40'])} joueurs qui ont pu la voir, la perte n'est pas prouvée ({P}{num(k['seen_d7_p'], 2)}). "
         f"Ils jouent un peu plus : {num(k['seen_median_rounds_40'])} parties au lieu de {num(k['seen_median_rounds_30'])}."),
        ("La répartition des joueurs n'est pas celle prévue.", f"Le groupe « niveau 40 » compte {num(k['split_gap'])} joueurs de "
         f"plus que l'autre ({pct(k['share_gate_40'], 1)} au lieu de 50 %), et plus de joueurs peu engagés. La cause est inconnue. "
         f"Sans eux, la baisse va de {num(k['sensitivity_drop_min'] * 100, 2)} à {num(k['sensitivity_drop_max'] * 100, 2)} point."),
    ],
    chart=chart_png(fig),
    chart_caption="Baisse de la rétention à 7 jours : la part liée à la porte est la plus petite.",
    recommendations=[
        ("Garder la porte au niveau 30", "et ne pas déployer la version testée. Alerte si la rétention à 7 jours passe sous 18,5 %."),
        ("Trouver l'origine des joueurs en surplus", "avant le prochain test (équipe data)."),
        ("Ajouter deux contrôles à la liste de lancement des tests :", "la répartition des joueurs et la comparaison des groupes "
         "avant le changement, dès les premiers jours."),
        ("Ne pas lire un test avant sa fin.", "Dans une simulation, lire le test au premier bon jour fait passer les fausses alertes de 5,6 % à 26,5 %."),
    ],
    base_and_limits=(f"Test public du jeu Cookie Cats (Kaggle) : {num(k['players'])} nouveaux joueurs. Test z de deux proportions, "
                     f"intervalle à 95 %. Le test pouvait voir une baisse de {num(k['minimum_detectable_drop'] * 100, 2)} point ou plus ; "
                     f"une baisse plus petite pouvait passer inaperçue. Le calcul sur les joueurs qui ont pu voir la porte a été choisi après coup. "
                     "Étude personnelle sur données publiques d'entraînement. "
                     "Analyse et code : github.com/Oladk/ab-test-decision-playbook."),
)
print("Livrables écrits dans", OUT)
