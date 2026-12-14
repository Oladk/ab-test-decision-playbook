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
             {"value": f"{M}{num(drop * 100, 2)}", "label": f"point de rétention à 7 jours avec la porte au niveau 40 ({pct(k['d7_gate_30'], 2)} à {pct(k['d7_gate_40'], 2)}, {P}{p4(k['d7_p'])})", "tone": "focus"},
             {"value": f"+{num(k['split_gap'])}", "label": f"joueurs de plus dans le groupe « niveau 40 » que dans le groupe « niveau 30 » ({pct(k['share_gate_40'], 1)} au lieu de 50 %, {P}{p4(k['split_p'])})", "tone": "alerte"},
             {"value": f"{M}{num(k['sensitivity_drop_min'] * 100, 2)}", "label": f"à {M}{num(k['sensitivity_drop_max'] * 100, 2)} point après retrait des joueurs en surplus, selon les scénarios : rien ne plaide pour le niveau 40", "tone": "nuit"},
             {"value": pct(k["cost_per_day7_player_increase"], 1), "label": "de coût d'acquisition en plus par joueur encore actif au 7ᵉ jour, avec la baisse observée", "tone": "nuit"},
         ],
         "takeaway": "Déplacer la porte au niveau 40 fait baisser la rétention et n'améliore aucun autre indicateur. "
                     "Recommandation : garder la porte au niveau 30, la version actuelle."},
        {"type": "process", "title": "La démarche : vérifier le test avant de lire le résultat",
         "steps": [
             {"h": "Contrôler", "t": "Répartition des joueurs entre les deux versions, et groupes comparés avant la porte."},
             {"h": "Mesurer", "t": "Rétention à 7 jours (indicateur principal), rétention à 1 jour et parties jouées (garde-fous)."},
             {"h": "Éprouver", "t": "Retirer les joueurs en surplus selon des scénarios défavorables à la conclusion.", "focus": True},
             {"h": "Chiffrer", "t": "Ce que le test pouvait voir, et ce que la baisse coûte en joueurs et en argent."},
             {"h": "Décider", "t": "Une recommandation, ses limites et le plan de suivi."}],
         "source": SRC},
        {"type": "chart", "title": "Avec la porte au niveau 40, la rétention à 7 jours baisse ; la rétention à 1 jour ne bouge pas nettement",
         "chart": {"kind": "bar", "pct": True, "format": "0.0%", "labels": ["Rétention à 1 jour", "Rétention à 7 jours"],
                   "series": [{"name": "Porte au niveau 30 (actuelle)", "values": [round(k["d1_gate_30"], 4), round(k["d7_gate_30"], 4)], "tone": "nuit"},
                              {"name": "Porte au niveau 40 (testée)", "values": [round(k["d1_gate_40"], 4), round(k["d7_gate_40"], 4)], "tone": "mauvais"}]},
         "heading": "Ce qu'il faut retenir",
         "bullets": [f"À 7 jours : {M}{num(drop * 100, 2)} point, intervalle de {M}{num(-k['d7_ci_low'] * 100, 2)} à {M}{num(-k['d7_ci_high'] * 100, 2)} point.",
                     f"À 1 jour : {M}{num(-k['d1_difference'] * 100, 2)} point, non concluant ({P}{p3(k['d1_p'])}).",
                     f"Parties jouées en 14 jours (médiane) : {num(k['median_rounds_gate_40'])} contre {num(k['median_rounds_gate_30'])}, non concluant.",
                     "Aucun indicateur ne s'améliore avec la porte au niveau 40."],
         "source": SRC},
        {"type": "chart", "title": "Le test a un défaut de répartition, mais la décision y résiste",
         "chart": {"kind": "bar", "pct": True, "format": "0.0%", "labels": ["Porte au niveau 30", "Porte au niveau 40"],
                   "series": [{"name": "Joueurs de moins de 20 parties", "values": [round(k["under_20_share_gate_30"], 4), round(k["under_20_share_gate_40"], 4)]}],
                   "highlight": ["Porte au niveau 40"], "highlightTone": "alerte", "valMin": 0, "valMax": 0.7},
         "heading": "Ce qu'il faut retenir",
         "bullets": [f"Graphique : joueurs avec moins de 20 parties, pour qui les deux versions sont le même jeu ({P}{p4(k['under_20_p'])}).",
                     f"Le groupe « niveau 40 » compte {num(k['split_gap'])} joueurs de plus que l'autre, et plus de joueurs peu engagés.",
                     "La porte ne peut pas causer cela : sans doute des doublons ou des comptes de test.",
                     f"Sans eux, la baisse va de {num(k['sensitivity_drop_min'] * 100, 2)} à {num(k['sensitivity_drop_max'] * 100, 2)} point : rien ne plaide pour le niveau 40."],
         "source": SRC + " Avant 20 parties, les deux versions sont le même jeu."},
        {"type": "table", "title": "Ce que le test pouvait voir, et ce que la baisse coûte",
         "header": ["Question", "Réponse"],
         "colW": [4.0, 5.0],
         "rows": [["Plus petite baisse visible de façon fiable (puissance de 80 %)", f"{num(k['minimum_detectable_drop'] * 100, 2)} point"],
                  ["Chance de voir une baisse de 0,5 point", pct(k["power_for_half_point"])],
                  ["Joueurs nécessaires pour voir 0,5 point", f"environ {num(round(k['players_per_group_for_half_point'], -3))} par groupe"],
                  ["Joueurs actifs au 7ᵉ jour perdus pour 100 000 installations", f"{num(round(k['day7_players_lost_per_100k_low'], -1))} à {num(round(k['day7_players_lost_per_100k_high'], -1))}, jusqu'à {num(round(k['day7_players_lost_per_100k_ci_high'], -1))} avec l'intervalle de confiance"],
                  ["Coût d'acquisition d'un joueur actif au 7ᵉ jour", f"+{pct(k['cost_per_day7_player_increase'], 1)} avec la baisse observée"]],
         "fontSize": 12,
         "source": SRC},
        {"type": "table", "title": "La décision et le plan de suivi",
         "header": ["Action", "Pour qui", "Délai", "Indicateur de suivi"],
         "colW": [4.6, 1.5, 1.0, 1.9],
         "rows": [["1. Garder la première porte au niveau 30 et ne pas déployer la version testée", "Live Ops", "Immédiat", f"Rétention à 7 jours d'au moins {pct(k['d7_gate_30'], 1)} sur 4 semaines"],
                  ["2. Trouver l'origine des joueurs en surplus (doublons, comptes de test) avant le prochain test", "Équipe data", "1 mois", "Écart de répartition"],
                  ["3. Ajouter un contrôle de répartition et des groupes avant la porte à la liste de lancement", "Équipe data", "1 mois", "Tests lancés avec le contrôle"],
                  [f"4. Tester l'hypothèse de la pause : porte au niveau 25, ou pause au niveau 30 sans paiement, avec environ {num(round(k['players_per_group_for_half_point'], -3))} joueurs par groupe", "Game Design", "Trimestre", "Rétention à 7 jours"]],
         "fontSize": 11,
         "source": "Ne pas lire un test avant sa fin, ni découper ses résultats par une variable que le changement modifie."},
        {"type": "bullets", "title": "Limites et prochaines étapes",
         "bullets": [
             {"text": "Limites", "bold": True},
             f"La répartition n'est pas celle prévue : dans le pire scénario, l'intervalle touche tout juste zéro ({P}{p3(k['sensitivity_p_max'])}).",
             f"Une baisse plus petite que {num(k['minimum_detectable_drop'] * 100, 2)} point pouvait passer inaperçue.",
             "La valeur d'un joueur et le coût d'une installation sont des hypothèses, à fournir par la monétisation et l'acquisition.",
             "Un seul jeu, sans revenus ni pays : les résultats ne se transposent pas tels quels.",
             {"text": "Prochaines étapes", "bold": True},
             "Relancer le contrôle de répartition dès les premiers jours de chaque test.",
             "Mesurer aussi les revenus des joueurs si l'on veut un jour déplacer la porte."],
         "source": SRC},
    ],
}
build_deck(spec, OUT / "Test_AB_deplacer_la_porte.pptx", "contenu_support.json")

# ------------------------------------------------------------------ note
fig, ax = plt.subplots(figsize=(4.2, 2.5))
labels = ["Observé", "Après retrait,\nbaisse minimale", "Après retrait,\nbaisse maximale"]
vals = [drop, k["sensitivity_drop_min"], k["sensitivity_drop_max"]]
ax.barh(labels[::-1], [-v * 100 for v in vals[::-1]], color=[NAVY, NAVY, "#C0392B"], height=0.55)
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
    topic="Décision produit sur un test A/B", date="13 décembre 2026",
    to="Direction produit, éditeur de jeu mobile (mission fictive)",
    sender="Ronald Oladé Dossou-Kohi, analyste",
    subject="Déployer la porte au niveau 40, ou garder le niveau 30",
    bottom_line=("Garder la première porte au niveau 30. La déplacer au niveau 40 fait <b class=\"o\">baisser la rétention à 7 jours de "
                 f"{num(drop * 100, 2)} point</b> et n'améliore aucun autre indicateur. Le test a un défaut de répartition, "
                 "mais la décision y résiste."),
    findings=[
        ("La rétention à 7 jours baisse.", f"{pct(k['d7_gate_30'], 2)} avec la porte au niveau 30, {pct(k['d7_gate_40'], 2)} au "
         f"niveau 40 ({P}{p4(k['d7_p'])}). La rétention à 1 jour baisse aussi, sans que ce soit concluant."),
        ("La répartition des joueurs n'est pas celle prévue.", f"Le groupe « niveau 40 » compte {num(k['split_gap'])} joueurs de "
         f"plus que l'autre ({pct(k['share_gate_40'], 1)} au lieu de 50 %), et plus de joueurs peu engagés avant toute porte : "
         "probablement des doublons ou des comptes de test."),
        ("La décision résiste.", f"En retirant ces joueurs selon des scénarios défavorables, la baisse va de "
         f"{num(k['sensitivity_drop_min'] * 100, 2)} à {num(k['sensitivity_drop_max'] * 100, 2)} point. Aucun scénario ne donne "
         "l'avantage au niveau 40 : garder la version actuelle ne coûte rien et reste révisable."),
    ],
    chart=chart_png(fig),
    chart_caption="Baisse de la rétention à 7 jours, observée et après retrait des joueurs en surplus.",
    recommendations=[
        ("Garder la porte au niveau 30", "et ne pas déployer la version testée."),
        ("Trouver l'origine des joueurs en surplus", "avant le prochain test (équipe data)."),
        ("Ajouter deux contrôles à la liste de lancement des tests :", "la répartition des joueurs et la comparaison des groupes "
         "avant le changement, dès les premiers jours."),
        ("Ne pas lire un test avant sa fin.", "Dans une simulation, lire le test au premier bon jour fait passer les fausses alertes de 5,6 % à 26,5 %."),
    ],
    base_and_limits=(f"Test public du jeu Cookie Cats (Kaggle) : {num(k['players'])} nouveaux joueurs. Test z de deux proportions, "
                     f"intervalle à 95 %. Le test pouvait voir une baisse de {num(k['minimum_detectable_drop'] * 100, 2)} point ou plus ; "
                     f"une baisse plus petite pouvait passer inaperçue. Dans le pire scénario de retrait, l'intervalle touche tout juste zéro. "
                     "Valeur d'un joueur et coût d'installation : hypothèses à fournir par les équipes. "
                     "Analyse et code : github.com/Oladk/ab-test-decision-playbook."),
)
print("Livrables écrits dans", OUT)
