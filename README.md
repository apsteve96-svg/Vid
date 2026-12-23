# AFRICREATOR STUDIO

Studio modulaire de création vidéo IA, pilotable depuis un téléphone Android.
Le téléphone sert d'interface de commande et de récupération des fichiers ;
les modèles vidéo lourds s'exécutent sur un runtime cloud GPU compatible.

## État actuel

Cette branche contient la fondation logicielle : catalogue de modèles,
gestionnaire de téléchargement/cache Hugging Face, registre multi-moteurs,
CLI et diagnostic des ressources cloud. Ce n'est pas encore un générateur
vidéo complet validé. Les adaptateurs Wan, LTX et ComfyUI restent désactivés
tant qu'ils n'ont pas passé des tests réels sur GPU.

## Principes

- Architecture multi-moteurs avec un contrat commun.
- Téléchargement à la demande et cache local au runtime.
- Aucun poids de modèle ni média généré dans Git.
- Aucun basculement automatique vers une API payante.
- Vérifier les licences et les exigences des modèles avant utilisation.
- Les runtimes gratuits peuvent être limités, interrompus ou dépourvus de GPU.

## Installation développeur

    python -m pip install -e ".[dev]"

## Commandes

    africreator list-engines
    africreator list-models
    africreator runtime-check
    africreator download <model_id>

Lancer d'abord runtime-check. Il inspecte GPU/VRAM, RAM, disque, CUDA et FFmpeg.
Il ne télécharge aucun modèle. Une détection GPU positive ne garantit pas
qu'un modèle donné pourra fonctionner : résolution, précision, offloading et
version du moteur changent fortement les besoins mémoire.

## Organisation

- src/africreator : logique du studio.
- config : catalogue de modèles et moteurs.
- docs : architecture, runtime cloud et politique des modèles.
- tests : tests automatisés.
- notebooks : prototypes cloud et essais documentés.

## Prochaines étapes

1. Valider le diagnostic sur Kaggle ou Colab avec un GPU réellement disponible.
2. Ajouter un notebook de prévol et de test FFmpeg léger.
3. Intégrer un premier moteur vidéo seulement après validation de ses dépendances,
   de sa licence et de sa consommation mémoire.
4. Construire ensuite l'interface Android/web et le pipeline voix, sous-titres,
   montage et export MP4.

Consulter ARCHITECTURE.md et docs/RUNTIME_DIAGNOSTIC.md avant les essais.
