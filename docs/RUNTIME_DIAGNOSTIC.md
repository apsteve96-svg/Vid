# Diagnostic du runtime cloud

Avant tout téléchargement de modèle, lancer :

    pip install -e .
    africreator runtime-check

Le diagnostic relève le GPU (PyTorch ou nvidia-smi), la VRAM libre, la RAM,
l'espace disque, le compilateur CUDA et FFmpeg. Il ne télécharge aucun poids,
n'appelle aucune API payante et ne garantit pas qu'un modèle pourra tenir en
mémoire. Les besoins exacts dépendent de la résolution, de la précision,
de l'offloading et de l'implémentation.

Le seuil de 8 Gio de VRAM libre est une alerte prudente, pas une exigence
universelle. Les sessions cloud sont temporaires : récupérer les MP4 avant
l'arrêt du runtime.
