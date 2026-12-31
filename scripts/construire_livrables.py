"""Builds the French deliverables: the PowerPoint deck (and its PDF) and the one-page memo PDF.

Every number is read from reports/chiffres_cles.csv (scripts/chiffres_cles.py). Three figures are typed by hand: the 18.5% alert (notebook 4) and the 5.6% and 26.5% false alarms (notebook 5).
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
from livrables import build_deck, num, pct  # noqa: E402
from note_simple import BLUE, CLAIR, NAVY as MARINE, SIGNATURE, build_note, image  # noqa: E402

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
        {"type": "stats", "title": "Déplacer la porte ne fait pas revenir plus de joueurs : la garder au niveau 30",
         "stats": [
             {"value": pct(k['d7_gate_40'], 1), "label": f"des joueurs reviennent après 7 jours quand la porte est au niveau 40, contre {pct(k['d7_gate_30'], 1)} au niveau 30", "tone": "mauvais"},
             {"value": f"+{num(k['split_gap'])}", "label": "joueurs de plus dans le groupe « niveau 40 », alors que les deux groupes devaient avoir la même taille", "tone": "alerte"},
             {"value": f"{M}{num(gate * 100, 2)}", "label": "point sur le retour à 7 jours de tous les joueurs, en ne comptant que l'effet de la porte : une baisse probable, pas prouvée", "tone": "alerte"},
             {"value": num(k["seen_median_rounds_40"]), "label": f"parties jouées (médiane) par ceux qui ont pu voir la porte au niveau 40, contre {num(k['seen_median_rounds_30'])} au niveau 30 : un peu plus de jeu, pas plus de retours", "tone": "nuit"},
         ],
         "takeaway": "La porte bloque le joueur, qui doit attendre ou payer pour continuer. La déplacer au niveau 40 ne fait pas revenir plus de joueurs ; le test ne mesure pas les revenus. "
                     "Recommandation : garder la porte au niveau 30, la version actuelle."},
        {"type": "process", "title": "La démarche : vérifier le test avant de lire le résultat",
         "steps": [
             {"h": "Contrôler", "t": "Répartition des joueurs entre les deux versions, et groupes comparés avant la porte."},
             {"h": "Mesurer", "t": "Rétention à 7 jours (indicateur principal), rétention à 1 jour et parties jouées (garde-fous)."},
             {"h": "Éprouver", "t": "Ne garder que les joueurs qui ont pu voir la porte, puis retirer les joueurs en surplus.", "focus": True},
             {"h": "Chiffrer", "t": "Ce que le test pouvait voir, et ce que la baisse coûte en joueurs."},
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
                     f"Sans eux, la baisse va de {num(k['sensitivity_drop_min'] * 100, 2)} à {num(k['sensitivity_drop_max_all_removed'] * 100, 2)} point."],
         "source": SRC + " Avant 20 parties, les deux versions sont le même jeu."},
        {"type": "table", "title": "Ce que le test pouvait voir, et ce que la porte coûte en joueurs",
         "header": ["Question", "Réponse"],
         "colW": [4.0, 5.0],
         "rows": [["Plus petite baisse visible de façon fiable (puissance de 80 %)", f"{num(k['minimum_detectable_drop'] * 100, 2)} point"],
                  ["Chance de voir une baisse de 0,5 point", pct(k["power_for_half_point"])],
                  ["Joueurs nécessaires pour voir 0,5 point", f"environ {num(round(k['players_per_group_for_half_point'], -3))} par groupe ; {num(round(k['installs_per_group_seen_only'], -3))} si l'on prévoit de ne comparer que ceux qui peuvent voir la porte"],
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
                  [f"4. Tester l'hypothèse de la pause : porte au niveau 25, ou pause au niveau 30 sans paiement, avec environ {num(round(k['installs_per_group_seen_only'], -3))} installations par groupe, en comparant les joueurs qui peuvent voir la porte", "Game Design", "Trimestre", "Rétention à 7 jours"]],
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
fig, ax = plt.subplots(figsize=(7.4, 1.75))
groupes = [(f"Tous les joueurs ({num(k['players'])})", k["d7_gate_30"], k["d7_gate_40"]),
           (f"Joueurs ayant joué au moins 30 parties ({num(k['seen_gate_30'] + k['seen_gate_40'])})", k["seen_d7_gate_30"], k["seen_d7_gate_40"])]
for i, (_, a, b) in enumerate(groupes):
    for y, v, coul, nom in ((i - 0.19, a, BLUE, "Blocage au niveau 30"), (i + 0.19, b, CLAIR, "Blocage au niveau 40")):
        ax.barh(y, v * 100, height=0.35, color=coul, label=nom if i == 0 else None)
        ax.text(v * 100 + 0.5, y, pct(v, 1), va="center", fontsize=9.5, color=MARINE)
ax.set_yticks(range(2), [g[0].replace(" (", "\n(") for g in groupes], fontsize=10)
ax.set(xlim=(0, 62), ylim=(1.5, -0.5), xticks=[])
ax.tick_params(length=0)
ax.legend(frameon=False, fontsize=9.5, loc="upper right")
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)

build_note(
    OUT / "Note_decision_test_AB.pdf",
    titre="Jeu mobile : laisser le premier blocage au niveau 30, car le déplacer ne fait pas revenir plus de joueurs",
    qui=SIGNATURE + "J'ai vérifié le test, comparé les deux versions du jeu et rédigé la décision. Outils : Python, SQL.",
    question="Cookie Cats est un jeu gratuit sur téléphone. Au niveau 30, le joueur est bloqué : il doit attendre, ou payer pour continuer. L'éditeur se demande s'il vaut mieux "
             f"placer ce blocage plus loin, au niveau 40. Il a donné au hasard l'une des deux versions à {num(k['players'])} nouveaux joueurs. Avec laquelle reviennent-ils le plus, une semaine plus tard ?",
    reponse=f"<b>Pas plus avec le niveau 40 : il ne faut rien changer.</b> Une semaine après l'installation, {pct(k['d7_gate_30'], 1)} des joueurs reviennent quand le blocage est au niveau 30, contre {pct(k['d7_gate_40'], 1)} au niveau 40. "
            "L'écart est petit, et il vient en partie d'une répartition inégale des joueurs. Mais rien ne montre que déplacer le blocage apporte quelque chose.",
    graphique_titre="Part des joueurs qui reviennent 7 jours après l'installation",
    graphique=image(fig),
    constats=[
        ("La plupart des joueurs n'ont jamais vu la différence.", f"Avant le niveau 30, les deux versions sont identiques. Or {num(100 * (1 - k['seen_share']))} joueurs sur 100 ont arrêté avant 30 parties : ils n'ont pas pu arriver jusqu'au blocage."),
        ("Chez ceux qui ont joué au moins 30 parties, l'écart est trop petit pour être sûr :", f"{pct(k['seen_d7_gate_30'], 1)} contre {pct(k['seen_d7_gate_40'], 1)}. Il peut être dû au hasard."),
        ("Les joueurs n'ont pas été répartis également.", f"La version « niveau 40 » a reçu {num(k['split_gap'])} joueurs de plus, surtout des gens qui jouent très peu. Cela fait baisser son résultat. La cause est inconnue."),
    ],
    recommandations=[
        ("Garder le blocage au niveau 30.", "Sans preuve d'un gain, un changement n'est qu'un risque."),
        ("Trouver pourquoi la répartition est inégale avant de lancer un autre test.", "Ensuite, la vérifier dès les premiers jours de chaque test."),
        ("Si l'on refait ce test, mesurer aussi l'argent dépensé,", f"et prévoir environ {num(round(k['installs_per_group_seen_only'], -3))} joueurs par version en ne comptant que ceux qui arrivent au blocage, pour confirmer un écart aussi petit."),
    ],
    reserves=[
        "Le test ne dit rien des revenus. Si le niveau 40 rapportait plus d'argent, la décision serait à revoir.",
        f"Une fois la répartition inégale prise en compte, déplacer le blocage ferait perdre environ {num(round(k['gate_players_lost_per_100k'], -1))} joueurs sur 100 000, et non les 800 que l'on croit voir sur le graphique. Cette perte peut aussi être nulle.",
        "C'est après les premiers résultats que j'ai décidé d'étudier à part les joueurs ayant fait au moins 30 parties. Leur résultat n'est donc qu'un indice.",
    ],
    sources="Source : test public du jeu Cookie Cats (Kaggle). Analyse, tableaux et code : github.com/Oladk/ab-test-decision-playbook",
)
print("Livrables écrits dans", OUT)
