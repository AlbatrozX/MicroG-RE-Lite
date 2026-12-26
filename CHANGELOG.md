# Français

## [8.6] — 2026-12-26

Version Lite basée sur MicroG RE officielle 8.0.0.

- Déclaration add-on / application complémentaire intégrée à l'APK : meta-data `com.albatrozx.microg_re_lite.ROLE = companion-gms-service`, `COMPANION_FOR = morphe-manager-extended`, `API_VERSION = 1`, plus description Android « Application complémentaire (add-on) de Morphe Manager Extended ». Aucun flag Android officiel générique companion/add-on n'existe : c'est le meilleur choix informatif, purement déclaratif, sans permission, sans comportement système modifié, invisibilité conservée. Morphe Manager Extended lit cette déclaration et l'affiche dans son tiroir « Informations de l'add-on ». La confiance reste le package `app.morphe.android.gms` et le certificat, la meta-data ne prouve rien à elle seule.
- Le reste est inchangé : bouton Huawei retiré, HMS Maps non compilé, service invisible sans icône, une seule entrée « Configurer dans MicroG RE Lite », mise à jour intégrée signée depuis GitHub.
- SHA-256 : `87d09dbffc7a7585edddd905625b696b6a9f033130e660ed76bd5393ed94e961`

Préparé avec l'aide d'une IA et testé par moi-même.

# English

## [8.6] — 2026-12-26

Lite version based on official MicroG RE 8.0.0.

- Built-in add-on / companion-app declaration inside the APK: meta-data `com.albatrozx.microg_re_lite.ROLE = companion-gms-service`, `COMPANION_FOR = morphe-manager-extended`, `API_VERSION = 1`, plus Android description “Companion app (add-on) of Morphe Manager Extended”. No official generic Android companion/add-on flag exists: this is the best informative choice, purely declarative, no permission, no system behaviour changed, invisibility preserved. Morphe Manager Extended reads this declaration and shows it in its “Add-on information” drawer. Trust remains the `app.morphe.android.gms` package and certificate; meta-data alone proves nothing.
- Everything else unchanged: Huawei button removed, HMS Maps not compiled, invisible service with no icon, single “Configure in MicroG RE Lite” entry, built-in signed updates from GitHub.
- SHA-256: `87d09dbffc7a7585edddd905625b696b6a9f033130e660ed76bd5393ed94e961`

Prepared with the help of an AI and tested by myself.

---

# Français

# Changelog

Préparé avec l'aide d'une IA et testé par moi-même.

## [8.5] — 2026-12-26

Version Lite basée sur MicroG RE officielle 8.0.0.

- Texte « Vous êtes à jour » exactement en trois paragraphes, sans répétition.
- Lignes « Noir pur » et « Effet de flou » supprimées des paramètres mais forcées activées ; « Langue » arrondie en haut et en bas.
- Bouton « Ouvrir » masqué dans la fiche Android : il reste « Configurer dans MicroG RE Lite », « Désinstaller » et « Forcer l’arrêt ».
- Retour direct dans Morphe Manager Extended quand un sous-paramètre est ouvert depuis le Manager ; application autonome sinon.

Préparé avec l'aide d'une IA et testé par moi-même.

## [8.5] — 2026-12-26

Lite version based on official MicroG RE 8.0.0.

- “Vous êtes à jour” text in exactly three paragraphs, with no repetition.
- “Noir pur” and “Effet de flou” rows removed from the settings but forced on; “Langue” rounded at the top and bottom.
- “Ouvrir” button hidden in the Android app info: “Configurer dans MicroG RE Lite”, “Désinstaller” and “Forcer l’arrêt” remain.
- Direct return to Morphe Manager Extended when a sub-setting is opened from the Manager; standalone otherwise.

Prepared with the help of an AI and tested by myself.

## [8.4] — 2026-12-26

Version Lite basée sur MicroG RE officielle 8.0.0.

- Bouton « Configurer dans MicroG RE Lite » remis dans les paramètres Android, en une seule entrée, sans doublon.
- Application totalement invisible : aucune icône possible, option d’affichage de l’icône retirée des paramètres.
- Menu « Vous êtes à jour » simplifié, sans répétition.

Préparé avec l'aide d'une IA et testé par moi-même.

## [8.4] — 2026-12-26

Lite version based on official MicroG RE 8.0.0.

- “Configurer dans MicroG RE Lite” button restored in the Android settings, as a single entry with no duplicate.
- Completely invisible application: no icon possible, and the show-icon option removed from the settings.
- Simplified “Vous êtes à jour” menu, with no repetition.

Prepared with the help of an AI and tested by myself.

## [8.3] — 2026-12-25

Version Lite basée sur MicroG RE officielle 8.0.0.

### Changements Lite

- Bouton « Huawei » de connexion retiré.
- HMS Maps non compilé ; variante Huawei jamais construite.
- Variante invisible **noicon**, **arm64** uniquement.
- `libpot.so` fermé de Morphe exclu (non redistribuable) : PoToken Morphe local absent / limité.
- Signature propre à la Lite, différente du certificat officiel Morphe : un YouTube patché officiel peut dire « pas recommandé ». Aucun contournement de signature.
- Mise à jour intégrée : télécharge l'APK signée depuis les releases GitHub de ce dépôt.
- `SHA256SUMS` publié avec la release 8.3.

### Téléchargement

- APK : [dernière release](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest) — `MicroG-RE-Lite-8.3.apk`.
- Vérifiez le SHA-256 publié dans la release avant d'installer.

---

# English

# Changelog

Prepared with the help of an AI and tested by myself.

## [8.3] — 2026-12-25

Lite version based on official MicroG RE 8.0.0.

### Lite changes

- “Huawei” sign-in button removed.
- HMS Maps not compiled; Huawei variant never built.
- Invisible **noicon** variant, **arm64** only.
- Morphe's closed `libpot.so` excluded (not redistributable): local Morphe PoToken absent / limited.
- Lite's own signature, different from the official Morphe certificate: an officially patched YouTube may say “not recommended”. No signature bypass.
- Built-in updates: downloads the signed APK from this repository's GitHub releases.
- `SHA256SUMS` published with the 8.3 release.

### Download

- APK: [latest release](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest) — `MicroG-RE-Lite-8.3.apk`.
- Check the SHA-256 published in the release before installing.
