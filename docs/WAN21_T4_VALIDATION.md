# Wan 2.1 — profil Colab validé

## Résultat expérimental

Une génération réelle a été exécutée le 23 décembre 2026 sur une Tesla T4 :
- PyTorch 2.14.1+cu130 ; Diffusers 0.43.0 ; Transformers 5.24.1 ; Hub 1.33.0.
- 14.56 Gio de VRAM totale ; environ 11 Gio de RAM disponible avant chargement.
- Modèle : `Wan-AI/Wan2.1-T2V-1.3B-Diffusers`.
- Chargement via `device_map="balanced"`, FP16, mémoire max GPU 12GB / CPU 9GB.
- Génération : 832×480, 9 images, 8 étapes, 8 fps.
- MP4 contrôlé par ffprobe : H.264, 832×480, 9 images, 1.125 s, 44,126 octets.

## Avertissements rencontrés

- `enable_vae_tiling()` n'existe pas sur le `WanPipeline` de cet environnement ; ne pas appeler cette méthode.
- `torchao` 0.10.0 était trop ancien pour l'option torchao de Diffusers ; le pipeline a tout de même chargé. Ne pas mettre à jour torchao sans nécessité démontrée.
- `torch_dtype` déclenche un FutureWarning dans cette version ; il n'a pas empêché le chargement. Le notebook garde le paramètre déjà validé.
- Le premier chargement sans device map a redémarré le noyau. La stratégie équilibrée a ensuite chargé le pipeline avec succès.
- Ne pas réexécuter une installation générale `pip install -U diffusers transformers ...` dans la session validée.

## Limites

Ce test est un smoke test technique très court. Il ne valide pas encore la qualité visuelle, les clips longs, la stabilité sur plusieurs jobs, la voix, les sous-titres ou la synchronisation labiale. Les sessions Colab sont temporaires : télécharger les MP4 sur le téléphone.
