# Note de décision : position de la première porte dans Cookie Cats

**Destinataires :** Direction, Produit, Live Ops
**Objet :** faut-il garder la première porte au niveau 40 ?

## Décision recommandée

**Garder la première porte au niveau 30.** Ne pas déployer la version au niveau 40.

## Ce que le test montre

Le test a porté sur 90 189 nouveaux joueurs, répartis au hasard entre les deux versions.

| Indicateur | Porte au niveau 30 | Porte au niveau 40 | Lecture |
|---|---|---|---|
| Rétention à 7 jours (indicateur de décision) | 19,02 % | 18,20 % | Baisse de 0,82 point, nette (p = 0,0016) |
| Rétention à 1 jour (garde-fou) | 44,82 % | 44,23 % | Légère baisse, non concluante |
| Parties jouées, médiane (garde-fou) | 17 | 16 | Pas de différence nette |

Une porte plus tardive ne fait pas jouer davantage, et elle fait perdre des joueurs à 7 jours. Deux méthodes différentes (test classique et bootstrap) donnent le même résultat.

## Ce que cela représente

- Pour 100 000 installations : environ **820 joueurs de moins** encore actifs au 7ᵉ jour (fourchette de 310 à 1 330).
- Chaque joueur encore actif au 7ᵉ jour coûte **4,5 % plus cher** à acquérir.
- Ordre de grandeur financier : entre 1 600 et 8 200 USD par mois pour 100 000 installations mensuelles, selon la valeur d'un joueur actif au 7ᵉ jour. Ces montants reposent sur des hypothèses indiquées dans l'analyse ; la Monétisation doit fournir les vraies valeurs.

## Fiabilité du résultat

- Le test était assez grand : il pouvait détecter une baisse de 0,73 point ou plus.
- Si la porte au niveau 40 était en réalité sans effet, un écart aussi net n'apparaîtrait par hasard que moins de 2 fois sur 1 000.
- Un point à vérifier : la répartition entre les deux versions est de 49,6 % / 50,4 %. L'écart est trop faible pour expliquer le résultat, mais l'équipe Data Engineering doit confirmer que l'affectation des joueurs a bien fonctionné.

## Prochaines étapes

1. **Live Ops :** porte au niveau 30 pour tous les nouveaux joueurs, avec un suivi de la rétention pendant 4 semaines.
2. **Data Engineering :** contrôle des journaux d'affectation et ajout de la date d'installation, du pays et de l'appareil dans les prochains exports.
3. **Produit :** tout nouveau test sur la porte suit le modèle de plan de test, avec environ 96 000 joueurs par groupe pour détecter un écart de 0,5 point.
4. **Monétisation et Finance :** fournir la valeur d'un joueur actif au 7ᵉ jour pour chiffrer les prochains tests avant leur lancement.
