# AFRICREATOR STUDIO

Studio modulaire de création vidéo IA, pilotable depuis un téléphone Android.
Le téléphone sert d'interface de commande et de récupération des fichiers ;
les modèles vidéo lourds s'exécutent sur un runtime cloud GPU compatible.

## État actuel

- **Wan 2.1 T2V 1.3B : premier smoke test réel réussi** sur Google Colab Tesla T4.
- Configuration observée : Diffusers 0.43.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, FP16.
- Sortie vérifiée : MP4 H.264, 832×480, 9 images, 1,125 seconde, 44 126 octets.
- Le test valide le chargement, l'inférence et l'export ; il ne valide pas encore la qualité, les clips longs, la voix ou la synchronisation labiale.
- L'adaptateur Wan est disponible dans cette branche. LTX et ComfyUI restent désactivés.

## Principes

- Architecture multi-moteurs avec un contrat commun.
- Téléchargement à la demande et cache local au runtime.
- Aucun poids de modèle ni média généré dans Git.
- Aucun basculement automatique vers une API payante.
- Vérifier les licences et les exigences des modèles avant utilisation.
- Les runtimes gratuits peuvent être limités, interrompus ou dépourvus de GPU.

## Installation

Base :
```bash
python -m pip install -e ".[dev]"
```

Dépendances du moteur vidéo (dans un runtime GPU compatible) :
```bash
python -m pip install -e ".[video,media]"
```

Ne pas exécuter une mise à niveau générale de PyTorch/CUDA dans Colab. Utiliser l'environnement GPU déjà fourni et suivre le notebook validé.

## Commandes

```bash
africreator list-engines
africreator list-models
africreator runtime-check
africreator download wan21-t2v-1.3b
```

## Essai Colab

Ouvrir [le notebook Wan 2.1 T4](notebooks/africreator_wan21_t4_validated.ipynb) dans Colab. Il contrôle les ressources, réutilise le cache Hugging Face, charge le pipeline avec placement mémoire équilibré, produit un court MP4 et vérifie le fichier.

## Limites connues

- Le premier test validé est très court (1,125 s). Les durées plus longues doivent être benchmarkées progressivement.
- Le présentateur est généré par texte ; la cohérence d'identité entre scènes et la synchronisation labiale ne sont pas encore implémentées.
- Le cache Colab peut disparaître avec la session. Télécharger les rendus sur le téléphone.
- Aucun service payant n'est activé automatiquement.

## Organisation

- `src/africreator` : logique du studio.
- `config` : catalogue de modèles et moteurs.
- `docs` : architecture, runtime cloud et politique des modèles.
- `tests` : tests automatisés.
- `notebooks` : exécution cloud.
