# Kit de recalcul

Ce kit permet à un tiers de recalculer la valeur du record sans le logiciel
mesuré.

| Élément | Contenu attendu |
|---|---|
| `sorties_kara/` | Les sorties brutes de KARA sur le jeu de données, telles que produites lors de la mesure. |
| `verite_terrain/` | La vérité terrain du jeu de données, ou la commande qui la télécharge depuis sa source publique avec son empreinte. |
| `score.py` | Le script de score : lit les deux dossiers, écrit la valeur et son unité. Bibliothèque standard de Python seulement, sauf mention contraire. |

Commande :

```
python score.py sorties_kara verite_terrain
```

Le script ne contacte aucun service et ne lit aucun fichier hors de ce kit.
