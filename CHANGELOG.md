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
