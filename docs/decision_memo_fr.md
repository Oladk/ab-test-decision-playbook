# Note de décision : position de la première porte dans Cookie Cats

**Destinataires :** Direction, Produit, Live Ops

**Objet :** faut-il déplacer la première porte au niveau 40 ?

## Décision recommandée

**Garder la première porte au niveau 30**, qui est la version actuelle. Ne pas déployer la version au niveau 40 : elle ne fait pas revenir plus de joueurs. La perte est probable, mais petite (environ 0,3 point) et pas prouvée. Le test ne mesure pas les revenus : la décision est à revoir si la porte au niveau 40 rapporte plus.

*Étude personnelle sur un jeu de données public d'entraînement, mission fictive.*

## Ce que le test montre

Le test a porté sur 90 189 nouveaux joueurs, répartis au hasard entre les deux versions.

| Indicateur | Porte au niveau 30 | Porte au niveau 40 | Lecture |
|---|---|---|---|
| Rétention à 7 jours (indicateur de décision) | 19,02 % | 18,20 % | Écart de 0,82 point (p = 0,0016), dont une partie seulement vient de la porte |
| Rétention à 1 jour (garde-fou) | 44,82 % | 44,23 % | Légère baisse, non concluante |
| Parties jouées, médiane (garde-fou) | 17 | 16 | Pas de différence nette |

Deux méthodes différentes (test classique et bootstrap) donnent le même écart.

## Quelle part vient vraiment de la porte ?

Un joueur de moins de 30 parties n'a pas pu atteindre le niveau 30 : pour lui, les deux versions sont le même jeu. On regarde donc à part les 33 269 joueurs qui ont pu voir la porte. Les deux groupes y sont équilibrés (16 656 contre 16 613).

| Joueurs de 30 parties ou plus | Porte au niveau 30 | Porte au niveau 40 | Lecture |
|---|---|---|---|
| Rétention à 7 jours | 43,88 % | 43,00 % | Baisse de 0,87 point, pas prouvée (intervalle de −1,94 à +0,19, p = 0,11) |
| Parties jouées, médiane | 72 | 75 | Un peu plus de parties |

Les joueurs qui ont pu voir la porte jouent un peu plus (75 parties au lieu de 72), mais ne reviennent pas plus après 7 jours. Rapportée à tous les joueurs installés, la perte liée à la porte est d'environ **0,32 point** (de 0,72 de moins à 0,07 de plus). Ce calcul a été choisi après une première lecture des résultats, et non prévu avant le test.

## Un défaut du test, et pourquoi la décision tient

- **Le défaut.** Le groupe « porte au niveau 40 » compte 789 joueurs de plus que le groupe « porte au niveau 30 » (50,4 % des joueurs au lieu de 50 %). Parmi les joueurs de moins de 20 parties, pour qui les deux versions sont le même jeu, ce groupe compte aussi plus de joueurs peu engagés (54,5 % contre 53,6 %). La porte ne peut pas en être la cause. La cause est inconnue : l'export ne contient aucun identifiant en double. Tout le surplus se trouve chez les joueurs de moins de 30 parties, ce qui tire la rétention du groupe vers le bas sans lien avec la porte.
- **Ce qui ne change pas.** En retirant ces joueurs selon des hypothèses défavorables à notre conclusion, la baisse va de 0,50 à 0,55 point si on les retire tous, et 0,69 au plus si on n'en retire que la moitié. Aucun scénario ne donne l'avantage à la porte au niveau 40. Dans le pire cas, la baisse n'est plus significative au seuil de 5 % (p = 0,056).
- **Ce que le test pouvait voir.** Il détectait de façon fiable une baisse de 0,73 point ou plus. Une baisse de 0,5 point n'aurait été vue qu'une fois sur deux.

## Où se situe la baisse

Le groupe « porte au niveau 40 » compte moins de joueurs revenus à la fois le lendemain et une semaine après (0,63 point de moins), et plus de joueurs absents le lendemain et au 7ᵉ jour (0,78 point de plus). Cela peut venir de la porte, mais aussi des joueurs en trop, qui tombent justement dans ce second cas. Les données ne permettent pas de trancher.

Une hypothèse classique en game design : une porte tôt impose une pause, qui évite aux joueurs de se lasser trop vite. C'est une piste à tester, pas un résultat de ce test.

## Ce que cela représente

- Pour 100 000 installations : environ **320 joueurs de moins** encore actifs au 7ᵉ jour liés à la porte. La fourchette va de 70 joueurs de plus à 720 de moins.
- Ordre de grandeur financier : entre 640 et 3 200 USD par mois pour 100 000 installations mensuelles, selon la valeur d'un joueur actif au 7ᵉ jour (2 à 10 USD). Ces montants reposent sur des hypothèses indiquées dans l'analyse ; la Monétisation doit fournir les vraies valeurs.

## Pourquoi cette décision est peu risquée

Garder la porte au niveau 30, c'est garder la version actuelle : rien à déployer, et la décision reste révisable. Une limite : le test ne dit rien des revenus de la porte.

## Prochaines étapes

1. **Live Ops :** porte au niveau 30 pour tous les nouveaux joueurs, avec un suivi de la rétention à 1 et 7 jours pendant 4 semaines (alerte si la rétention à 7 jours passe sous 18,5 % pour 45 000 installations, ou sous 18,2 % pour 10 000).
2. **Data Engineering :** expliquer l'écart de 789 joueurs (journaux d'affectation par jour d'installation et version de l'application) avant le prochain test, et ajouter la date d'installation, le pays et l'appareil dans les prochains exports.
3. **Game Design :** tester l'hypothèse de la pause, par exemple une porte plus tôt (niveau 25) ou une pause au niveau 30 sans paiement, avec environ 57 000 installations par groupe, en comparant les joueurs qui peuvent voir la porte, pour détecter un écart de 0,5 point.
4. **Monétisation et Finance :** fournir la valeur d'un joueur actif au 7ᵉ jour pour chiffrer les prochains tests avant leur lancement.
