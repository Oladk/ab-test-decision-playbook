# Note de décision : position de la première porte dans Cookie Cats

**Destinataires :** Direction, Produit, Live Ops

**Objet :** faut-il déplacer la première porte au niveau 40 ?

## Décision recommandée

**Garder la première porte au niveau 30**, qui est la version actuelle. Ne pas déployer la version au niveau 40.

## Ce que le test montre

Le test a porté sur 90 189 nouveaux joueurs, répartis au hasard entre les deux versions.

| Indicateur | Porte au niveau 30 | Porte au niveau 40 | Lecture |
|---|---|---|---|
| Rétention à 7 jours (indicateur de décision) | 19,02 % | 18,20 % | Baisse de 0,82 point, nette (p = 0,0016) |
| Rétention à 1 jour (garde-fou) | 44,82 % | 44,23 % | Légère baisse, non concluante |
| Parties jouées, médiane (garde-fou) | 17 | 16 | Pas de différence nette |

Une porte plus tardive ne fait pas jouer davantage, et la rétention à 7 jours baisse. Deux méthodes différentes (test classique et bootstrap) donnent le même résultat.

## Un défaut du test, et pourquoi la décision tient

- **Le défaut.** Le groupe « porte au niveau 40 » compte 789 joueurs de plus que le groupe « porte au niveau 30 » (50,4 % des joueurs au lieu de 50 %). Parmi les joueurs de moins de 20 parties, pour qui les deux versions sont le même jeu, ce groupe compte aussi plus de joueurs peu engagés (54,5 % contre 53,6 %). La porte ne peut pas en être la cause. Le groupe contient donc peut-être quelques centaines de joueurs en trop (doublons, comptes de test), ce qui tirerait sa rétention vers le bas sans lien avec la porte.
- **Ce qui ne change pas.** En retirant ces joueurs selon des hypothèses défavorables à notre conclusion, la baisse reste comprise entre 0,50 et 0,69 point. Aucun scénario ne donne l'avantage à la porte au niveau 40. Dans le pire cas, la baisse n'est plus significative au seuil de 5 % (p = 0,056).
- **Ce que le test pouvait voir.** Il détectait de façon fiable une baisse de 0,73 point ou plus. Une baisse de 0,5 point n'aurait été vue qu'une fois sur deux.

## Où se situe la baisse

Le groupe « porte au niveau 40 » compte moins de joueurs revenus à la fois le lendemain et une semaine après (0,63 point de moins), et plus de joueurs jamais revenus (0,78 point de plus). Cela peut venir de la porte, mais aussi des joueurs en trop, qui tombent justement dans « jamais revenus ». Les données ne permettent pas de trancher.

Une hypothèse classique en game design : une porte tôt impose une pause, qui évite aux joueurs de se lasser trop vite. C'est une piste à tester, pas un résultat de ce test.

## Ce que cela représente

- Pour 100 000 installations : environ **500 à 820 joueurs de moins** encore actifs au 7ᵉ jour, selon le scénario retenu ; l'incertitude d'échantillonnage élargit encore cette fourchette.
- Avec la baisse observée, chaque joueur encore actif au 7ᵉ jour coûte **4,5 % plus cher** à acquérir.
- Ordre de grandeur financier : entre 1 000 et 8 200 USD par mois pour 100 000 installations mensuelles, selon la baisse retenue et la valeur d'un joueur actif au 7ᵉ jour (2 à 10 USD). Ces montants reposent sur des hypothèses indiquées dans l'analyse ; la Monétisation doit fournir les vraies valeurs.

## Pourquoi cette décision est peu risquée

Garder la porte au niveau 30, c'est garder la version actuelle : cela ne coûte rien et reste révisable. Le défaut du test change l'ampleur de la perte, pas la décision.

## Prochaines étapes

1. **Live Ops :** porte au niveau 30 pour tous les nouveaux joueurs, avec un suivi de la rétention à 1 et 7 jours pendant 4 semaines (repères : 44,8 % et 19,0 %).
2. **Data Engineering :** expliquer l'écart de 789 joueurs (journaux d'affectation par jour d'installation et version de l'application, doublons et comptes de test) avant le prochain test, et ajouter la date d'installation, le pays et l'appareil dans les prochains exports.
3. **Game Design :** tester l'hypothèse de la pause, par exemple une porte plus tôt (niveau 25) ou une pause au niveau 30 sans paiement, avec environ 96 000 joueurs par groupe pour détecter un écart de 0,5 point.
4. **Monétisation et Finance :** fournir la valeur d'un joueur actif au 7ᵉ jour pour chiffrer les prochains tests avant leur lancement.
