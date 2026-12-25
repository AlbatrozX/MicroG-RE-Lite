# Français

# Sécurité

## Signaler un problème

- Pour un problème de sécurité sensible, utilisez si possible le signalement privé de GitHub (*Security → Report a vulnerability*) sur ce dépôt.
- Sinon, ouvrez une issue en décrivant le problème **sans** donnée sensible : jamais de mot de passe, de jeton de compte, de code de connexion, ni de capture montrant ces informations.
- Précisez la version Lite (par exemple 8.3), le modèle d'appareil, la version d'Android et les étapes pour reproduire.

Préparé avec l'aide d'une IA et testé par moi-même.

## Signature et téléchargement

- Téléchargez l'APK **uniquement** depuis les [releases de ce dépôt](https://github.com/AlbatrozX/MicroG-RE-Lite/releases).
- La version Lite est signée avec ma propre clé, différente du certificat officiel Morphe : un YouTube patché officiel peut la dire « pas recommandé ». Aucun contournement de signature n'est fait.
- Vérifiez l'empreinte SHA-256 de l'APK avec le fichier `SHA256SUMS` publié dans la release avant d'installer.
- La mise à jour intégrée télécharge l'APK signée depuis les releases GitHub de ce dépôt, aucun autre serveur.
- `libpot.so`, bibliothèque fermée de Morphe, est exclue : le PoToken Morphe local est absent ou limité.

## Périmètre

Ce dépôt publie une variante Lite allégée de MicroG RE (bouton Huawei retiré, HMS Maps non compilé, invisible noicon, arm64). Les problèmes du code d'origine relèvent aussi des projets amont : [MorpheApp/MicroG-RE](https://github.com/MorpheApp/MicroG-RE) et [microg/GmsCore](https://github.com/microg/GmsCore). Projet indépendant, non affilié à Morphe, microG, Google ou YouTube.

---

# English

# Security

## Reporting a problem

- For a sensitive security problem, use GitHub private reporting (*Security → Report a vulnerability*) on this repository if available.
- Otherwise, open an issue describing the problem **without** sensitive data: never a password, account token, sign-in code, or a screenshot showing them.
- State the Lite version (for example 8.3), device model, Android version and steps to reproduce.

Prepared with the help of an AI and tested by myself.

## Signing and downloads

- Download the APK **only** from this repository's [releases](https://github.com/AlbatrozX/MicroG-RE-Lite/releases).
- The Lite build is signed with my own key, different from the official Morphe certificate: an officially patched YouTube may call it “not recommended”. No signature bypass is done.
- Check the APK SHA-256 fingerprint against the `SHA256SUMS` file published in the release before installing.
- The built-in updater downloads the signed APK from this repository's GitHub releases, no other server.
- `libpot.so`, Morphe's closed library, is excluded: the local Morphe PoToken is absent or limited.

## Scope

This repository publishes a trimmed Lite variant of MicroG RE (Huawei button removed, HMS Maps not compiled, invisible noicon, arm64). Problems in the original code also belong to the upstream projects: [MorpheApp/MicroG-RE](https://github.com/MorpheApp/MicroG-RE) and [microg/GmsCore](https://github.com/microg/GmsCore). Independent project, not affiliated with Morphe, microG, Google or YouTube.

## Installation simple et sécurité (débutants)

- **Android 10 et plus récent** sont pris en charge (l'application demande au minimum une version plus ancienne, donc Android 10+ fonctionne).
- Téléchargez l'APK **uniquement** depuis les releases GitHub de Lucas Soboul (AlbatrozX) : Morphe Manager Extended et MicroG RE Lite se mettent à jour depuis leurs dépôts GitHub respectifs, liés entre eux par la passerelle Paramètres MicroG intégrée.
- Android peut afficher « source inconnue » ou un avertissement Play Protect : c'est normal pour une application installée hors Play Store. Aucun contournement n'est fait : Android garde ses avertissements et vous confirmez chaque installation.
- Vérifiez l'empreinte **SHA-256** publiée avec chaque release et la signature stable de Lucas avant d'installer un fichier venu d'ailleurs. Ne téléchargez jamais ces applications depuis un site tiers.
- Projet indépendant et non officiel, sans affiliation avec Morphe, microG, Google ou YouTube. Licences des projets d'origine respectées (voir LICENSE / NOTICE). Aucun YouTube patché n'est intégré ni distribué.
- Parcours débutant : « Tout préparer automatiquement » guide la première installation, la version recommandée est sélectionnée automatiquement, le téléchargement se fait dans l'application (fenêtre guidée) et le fichier téléchargé est repris automatiquement pour continuer le patch.

## Easy install and safety (beginners)

- **Android 10 and newer** are supported (the app's minimum is older, so Android 10+ works).
- Download the APK **only** from Lucas Soboul's (AlbatrozX) GitHub releases: Morphe Manager Extended and MicroG RE Lite update from their respective GitHub repositories, linked by the built-in MicroG settings gateway.
- Android may show an "unknown source" or Play Protect warning: this is normal outside the Play Store. Nothing is bypassed: Android keeps its warnings and you confirm every install.
- Check the **SHA-256** fingerprint published with each release and Lucas's stable signature before installing a file from anywhere else. Never download these apps from a third-party site.
- Independent unofficial project, not affiliated with Morphe, microG, Google or YouTube. Upstream licences are respected (see LICENSE / NOTICE). No patched YouTube is bundled or distributed.
- Beginner flow: "Tout préparer automatiquement" guides first install, the recommended version is selected automatically, downloading happens inside the app (guided window) and the downloaded file is picked up automatically to continue patching.
