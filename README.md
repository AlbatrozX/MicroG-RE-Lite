# Français

# MicroG-RE-Lite

<p align="center">
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest"><img src="https://img.shields.io/github/v/release/AlbatrozX/MicroG-RE-Lite?style=for-the-badge&color=89b4fa&labelColor=1e1e2e&label=Derni%C3%A8re%20version" alt="Dernière version" /></a>
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases"><img src="https://img.shields.io/github/downloads/AlbatrozX/MicroG-RE-Lite/total?style=for-the-badge&color=a6da95&labelColor=1e1e2e&label=T%C3%A9l%C3%A9chargements" alt="Téléchargements" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache--2.0-f9e2af?style=for-the-badge&labelColor=1e1e2e" alt="Licence Apache-2.0" /></a>
  <img src="https://img.shields.io/badge/Android-arm64%20%C2%B7%20noicon-94e2d5?style=for-the-badge&labelColor=1e1e2e" alt="Android arm64, noicon" />
</p>

![MicroG-RE-Lite](preview-fr.png)

<p align="center">
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest"><img src="https://img.shields.io/badge/%E2%AC%87%20T%C3%A9l%C3%A9charger%20la%20release-1f6feb?style=for-the-badge" alt="Télécharger la release" /></a>
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite"><img src="https://img.shields.io/badge/Code%20source-21262d?style=for-the-badge" alt="Code source" /></a>
</p>

**[⬇ Télécharger MicroG RE Lite 8.7 (APK)](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest)** · [Code source](https://github.com/AlbatrozX/MicroG-RE-Lite) · [Page vitrine](https://albatrozx.github.io/MicroG-RE-Lite/) · [Sécurité](SECURITY.md) · [Changelog](CHANGELOG.md) · [Contribuer](CONTRIBUTING.md)

🇫🇷 FR — Français · [🌐 EN — English](#english)

**Version Lite 8.7**, basée sur **MicroG RE officielle 8.0.0** (MorpheApp/MicroG-RE), elle-même basée sur microG GmsCore. Une variante allégée, invisible et sans Huawei visible, pensée pour les appareils Android arm64 classiques (par exemple Samsung).

Préparé avec l'aide d'une IA et testé par moi-même.

> [!WARNING]
> **Signature différente de l'officielle Morphe.** Cette version Lite est signée avec ma propre clé, pas avec le certificat officiel Morphe. Un YouTube patché avec les patchs Morphe officiels peut donc dire que ce MicroG n'est **« pas recommandé »**, voire ne pas le reconnaître comme le MicroG officiel. Aucun contournement de signature n'est fait ici. Si vous avez besoin de la reconnaissance officielle Morphe, installez plutôt la [MicroG RE officielle](https://github.com/MorpheApp/MicroG-RE).
>
> **PoToken interne Morphe absent dans Lite, PotHelper officiel à côté.** La bibliothèque fermée `libpot.so` de Morphe n'est pas redistribuable par un fork : elle est **exclue** de Lite. En revanche **PotHelper est l'application dédiée officielle de MorpheApp** (github.com/MorpheApp/PotHelper) : Patch Manager Extended propose un bouton qui la télécharge depuis sa source officielle et l'installe à côté de MicroG, sans fusion. Ce n’est ni une version non officielle, ni une copie réduite. À savoir : le dépôt PotHelper est archivé et Morphe indique qu’il est remplacé par MicroG RE 8.0 ou plus récent avec les derniers patchs ; le bouton reste utile pour les applications patchées qui le demandent encore.
>
> **Pas pour les appareils Huawei.** Le bouton « Huawei » de connexion est retiré et HMS Maps n'est pas compilé. Si votre appareil dépend de Huawei/HMS, utilisez la version officielle.

## Ce que change la version Lite

| | MicroG RE officielle 8.0.0 | MicroG RE Lite 8.7 |
|---|---|---|
| Base | MorpheApp/MicroG-RE 8.0.0 | Même base, allégée |
| Bouton « Huawei » de connexion | Présent | **Retiré** |
| HMS Maps | Compilé | **Non compilé** |
| Icône au lanceur | Selon variante | **Invisible (noicon)** |
| Architecture | Plusieurs variantes | **arm64 uniquement** |
| `libpot.so` (fermé, Morphe) | Inclus dans l'officielle | **Exclu** (non redistribuable) |
| PoToken Morphe local | Oui | **Absent / limité** |
| Signature | Certificat officiel Morphe | **Ma propre clé** (différente) |
| Mise à jour intégrée | Oui | Oui, télécharge l'APK signée depuis les releases GitHub de ce dépôt |

Le reste suit MicroG RE : même package `app.morphe.android.gms`, mêmes services pour les applications patchées, interface et réglages MicroG RE.

## Installation

1. Téléchargez l'APK `MicroG-RE-Lite-8.7.apk` depuis la [dernière release](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest). Téléchargez-la **uniquement** depuis ce dépôt.
2. Vérifiez son empreinte SHA-256 avec le fichier `SHA256SUMS.txt` publié dans la release.
3. Installez l'APK (Android demandera d'autoriser l'installation depuis votre navigateur ou votre gestionnaire de fichiers).
4. L'application est **invisible (noicon)** : aucune icône au lanceur, c'est normal. On y accède par les réglages de l'application patchée qui l'utilise, ou via **Paramètres → Applications → MicroG RE Lite → Configurer dans MicroG RE Lite**.
5. Connectez votre compte Google dans MicroG si l'application patchée le demande, comme avec MicroG RE officielle.

### Si MicroG RE officielle est déjà installée

La signature étant différente, Android refusera d'installer la Lite par-dessus l'officielle (et inversement). Désinstallez d'abord l'ancienne version, puis installez la Lite ; il faudra reconnecter votre compte dans MicroG. Les mises à jour Lite → Lite, elles, s'installent par-dessus sans désinstallation, car la clé de signature Lite reste la même.

## Mise à jour intégrée

La mise à jour intégrée télécharge l'APK signée publiée dans les [releases GitHub de ce dépôt](https://github.com/AlbatrozX/MicroG-RE-Lite/releases) et propose son installation. Aucun autre serveur de mise à jour n'est utilisé pour la Lite. Vous pouvez aussi mettre à jour manuellement depuis la page des releases, en vérifiant le SHA-256.

## Limites connues

- **Reconnaissance Morphe officielle non garantie** : signature différente, voir l'avertissement en haut. Un YouTube patché officiel peut afficher « pas recommandé ».
- **PoToken interne Morphe absent dans Lite** : `libpot.so` fermé exclu. **PotHelper, lui, est officiel MorpheApp** et s'installe à côté via le bouton de Patch Manager Extended, depuis github.com/MorpheApp/PotHelper.
- **Huawei / HMS** : bouton retiré, HMS Maps non compilé, variante Huawei jamais construite. Des chaînes de texte Huawei traduites peuvent subsister dans les ressources, inertes.
- **arm64 uniquement** : ne s'installera pas sur un appareil 32 bits ou x86.
- **Invisible (noicon)** : pas d'icône au lanceur, par choix.

## Confidentialité et sécurité

- Téléchargez l'APK uniquement depuis les releases de ce dépôt et vérifiez le SHA-256 publié.
- Ne partagez jamais votre mot de passe, vos jetons de compte ou vos codes de connexion dans une issue.
- Signaler un problème de sécurité : voir [SECURITY.md](SECURITY.md).

## Crédits

- [MorpheApp/MicroG-RE](https://github.com/MorpheApp/MicroG-RE) — MicroG RE, base de cette version Lite.
- [microg/GmsCore](https://github.com/microg/GmsCore) — microG, projet d'origine.
- Version Lite 8.7 préparée et publiée par AlbatrozX.

Projet indépendant, non affilié à Morphe, microG, Google ou YouTube. Les noms cités servent uniquement à décrire l'origine du logiciel.

Préparé avec l'aide d'une IA et testé par moi-même.

## Licence

Apache-2.0 — voir [LICENSE](LICENSE) et [NOTICE-LITE.md](NOTICE-LITE.md). Le code d'origine reste sous la licence Apache-2.0 de microG / MicroG RE ; gardez les mentions d'origine et le nom de AlbatrozX pour la partie Lite. `libpot.so` et l'API de jetons Morphe ne sont **pas** couverts par Apache-2.0 et ne sont pas inclus ici.

---

### Déclaration add-on (depuis Lite 8.6, renommée en 8.7)

MicroG RE Lite déclare son rôle d'application complémentaire dans son APK : meta-data `com.albatrozx.microg_re_lite.ROLE = companion-gms-service`, `COMPANION_FOR = patch-manager-extended` (ancien alias conservé / legacy alias kept : `COMPANION_FOR_ALIAS = morphe-manager-extended`), `API_VERSION = 1`, plus une description Android. Il n'existe aucun flag Android officiel générique companion/add-on : c'est purement informatif, sans permission et sans comportement système modifié. Patch Manager Extended lit cette déclaration dans son tiroir « Informations de l'add-on ». La confiance reste le package et le certificat. Depuis Lite 8.7, la page « À propos de MicroG RE Lite — licences » dans l’application liste aussi l’origine et les licences (AlbatrozX, Apache-2.0, `libpot.so` fermé exclu).


## Installation simple et sécurité (débutants)

- **Android 10 et plus récent** sont pris en charge (l'application demande au minimum une version plus ancienne, donc Android 10+ fonctionne).
- Téléchargez l'APK **uniquement** depuis les releases GitHub de AlbatrozX : Patch Manager Extended et MicroG RE Lite se mettent à jour depuis leurs dépôts GitHub respectifs, liés entre eux par la passerelle Paramètres MicroG intégrée.
- Android peut afficher « source inconnue » ou un avertissement Play Protect : c'est normal pour une application installée hors Play Store. Aucun contournement n'est fait : Android garde ses avertissements et vous confirmez chaque installation.
- Vérifiez l'empreinte **SHA-256** publiée avec chaque release et la signature stable de AlbatrozX avant d'installer un fichier venu d'ailleurs. Ne téléchargez jamais ces applications depuis un site tiers.
- Projet indépendant et non officiel, sans affiliation avec Morphe, microG, Google ou YouTube. Licences des projets d'origine respectées (voir LICENSE / NOTICE). Aucun YouTube patché n'est intégré ni distribué.
- Parcours débutant : « Tout préparer automatiquement » guide la première installation, la version recommandée est sélectionnée automatiquement, le téléchargement se fait dans l'application (fenêtre guidée) et le fichier téléchargé est repris automatiquement pour continuer le patch.


## Écosystème simple pour débutants

1. Installe d'abord Patch Manager Extended depuis ses releases GitHub AlbatrozX.
2. Ouvre-le et appuie sur « Tout préparer automatiquement » : il te guide pour MicroG RE Lite, sans PotHelper par défaut.
3. Choisis l'application à patcher, laisse la version recommandée, télécharge le fichier original sans l'installer, puis reviens patcher.
4. Si YouTube dit que MicroG n'est pas recommandé et que l'écran confirme bien MicroG RE Lite installé depuis Extended, appuie sur « Ignorer ». Sinon, ne désinstalle rien et reviens dans Extended.
5. Ne désactive jamais Play Protect. Si Android bloque un fichier comme nuisible, arrête-toi, supprime-le et retélécharge-le depuis GitHub AlbatrozX.

Projet indépendant, non affilié à Morphe, microG, ReVanced, Google ou YouTube. Le nom Morphe reste utilisé de façon descriptive pour indiquer la base ; un renommage complet reste une décision d'AlbatrozX à valider. `libpot.so` et l'API PoToken Morphe sont fermés et absents de Lite : la lecture peut bufferiser ou s'arrêter, le MicroG officiel reste l'option PoToken complète. Base MicroG 8.0.0 : présence des correctifs de sécurité microG 0.3.19 non confirmée, préfère l'officiel à jour pour un usage sensible.

Certificat de signature AlbatrozX (Manager et Lite) : `9421d43c86a4497bdd3b3d9fe89dcee35f39b18195b31ea5ad16621e31c7af5e`.

# English

# MicroG-RE-Lite

<p align="center">
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest"><img src="https://img.shields.io/github/v/release/AlbatrozX/MicroG-RE-Lite?style=for-the-badge&color=89b4fa&labelColor=1e1e2e&label=Latest%20release" alt="Latest release" /></a>
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases"><img src="https://img.shields.io/github/downloads/AlbatrozX/MicroG-RE-Lite/total?style=for-the-badge&color=a6da95&labelColor=1e1e2e&label=Downloads" alt="Downloads" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-f9e2af?style=for-the-badge&labelColor=1e1e2e" alt="Apache-2.0 License" /></a>
  <img src="https://img.shields.io/badge/Android-arm64%20%C2%B7%20noicon-94e2d5?style=for-the-badge&labelColor=1e1e2e" alt="Android arm64, noicon" />
</p>

![MicroG-RE-Lite](preview-en.png)

<p align="center">
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest"><img src="https://img.shields.io/badge/%E2%AC%87%20Download%20the%20release-1f6feb?style=for-the-badge" alt="Download the release" /></a>
  <a href="https://github.com/AlbatrozX/MicroG-RE-Lite"><img src="https://img.shields.io/badge/Source%20code-21262d?style=for-the-badge" alt="Source code" /></a>
</p>

**[⬇ Download MicroG RE Lite 8.7 (APK)](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest)** · [Source code](https://github.com/AlbatrozX/MicroG-RE-Lite) · [Showcase page](https://albatrozx.github.io/MicroG-RE-Lite/) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

[🇫🇷 FR — Français](#français) · 🌐 EN — English

**Lite version 8.7**, based on **official MicroG RE 8.0.0** (MorpheApp/MicroG-RE), itself based on microG GmsCore. A trimmed, invisible variant with no visible Huawei parts, made for regular arm64 Android devices (for example Samsung).

Prepared with the help of an AI and tested by myself.

> [!WARNING]
> **Different signature from official Morphe.** This Lite build is signed with my own key, not with the official Morphe certificate. A YouTube patched with the official Morphe patches may therefore say this MicroG is **“not recommended”**, or may not recognise it as the official MicroG. No signature bypass is done here. If you need official Morphe recognition, install the [official MicroG RE](https://github.com/MorpheApp/MicroG-RE) instead.
>
> **Local Morphe PoToken absent in Lite, official PotHelper beside it.** Morphe's closed `libpot.so` library may not be redistributed by a fork: it is **excluded** from Lite. **PotHelper, however, is MorpheApp's official companion application** (github.com/MorpheApp/PotHelper): Patch Manager Extended offers a button that downloads it from its official source and installs it beside MicroG, with no fusion. It is neither an unofficial version nor a reduced copy. Note: the PotHelper repository is archived and Morphe says it is superseded by MicroG RE 8.0 or newer with the latest patches; the button remains useful for patched applications that still ask for it.
>
> **Not for Huawei devices.** The “Huawei” sign-in button is removed and HMS Maps is not compiled. If your device depends on Huawei/HMS, use the official build.

## What the Lite version changes

| | Official MicroG RE 8.0.0 | MicroG RE Lite 8.7 |
|---|---|---|
| Base | MorpheApp/MicroG-RE 8.0.0 | Same base, trimmed |
| “Huawei” sign-in button | Present | **Removed** |
| HMS Maps | Compiled | **Not compiled** |
| Launcher icon | Depends on variant | **Invisible (noicon)** |
| Architecture | Several variants | **arm64 only** |
| `libpot.so` (closed, Morphe) | Included in the official build | **Excluded** (not redistributable) |
| Local Morphe PoToken | Yes | **Absent / limited** |
| Signature | Official Morphe certificate | **My own key** (different) |
| Built-in updates | Yes | Yes, downloads the signed APK from this repository's GitHub releases |

Everything else follows MicroG RE: same `app.morphe.android.gms` package, same services for patched apps, same MicroG RE interface and settings.

## Installation

1. Download `MicroG-RE-Lite-8.7.apk` from the [latest release](https://github.com/AlbatrozX/MicroG-RE-Lite/releases/latest). Download it **only** from this repository.
2. Check its SHA-256 fingerprint against the `SHA256SUMS.txt` file published in the release.
3. Install the APK (Android will ask you to allow installs from your browser or file manager).
4. The app is **invisible (noicon)**: no launcher icon, that is expected. Reach it from the patched app that uses it, or via **Settings → Apps → MicroG RE Lite → Configure in MicroG RE Lite**.
5. Sign in to your Google account in MicroG if the patched app asks for it, just like with official MicroG RE.

### If official MicroG RE is already installed

Because the signature differs, Android will refuse to install Lite over the official build (and the other way round). Uninstall the old build first, then install Lite; you will need to sign in to your account in MicroG again. Lite-to-Lite updates install over the previous version without uninstalling, because the Lite signing key stays the same.

## Built-in updates

The built-in updater downloads the signed APK published in this repository's [GitHub releases](https://github.com/AlbatrozX/MicroG-RE-Lite/releases) and offers to install it. No other update server is used for Lite. You can also update manually from the releases page, checking the SHA-256.

## Known limitations

- **Official Morphe recognition not guaranteed**: different signature, see the warning at the top. An officially patched YouTube may show “not recommended”.
- **Local Morphe PoToken absent in Lite**: closed `libpot.so` excluded. **PotHelper is official MorpheApp** and installs beside MicroG through the Patch Manager Extended button, from github.com/MorpheApp/PotHelper.
- **Huawei / HMS**: button removed, HMS Maps not compiled, Huawei variant never built. Translated Huawei text strings may remain in resources, inert.
- **arm64 only**: will not install on a 32-bit or x86 device.
- **Invisible (noicon)**: no launcher icon, by design.

## Privacy and security

- Download the APK only from this repository's releases and check the published SHA-256.
- Never share your password, account tokens or sign-in codes in an issue.
- Reporting a security problem: see [SECURITY.md](SECURITY.md).

## Credits

- [MorpheApp/MicroG-RE](https://github.com/MorpheApp/MicroG-RE) — MicroG RE, the base of this Lite version.
- [microg/GmsCore](https://github.com/microg/GmsCore) — microG, the original project.
- Lite version 8.7 prepared and published by AlbatrozX.

Independent project, not affiliated with Morphe, microG, Google or YouTube. Names are mentioned only to describe the software's origin.

Prepared with the help of an AI and tested by myself.

## Licence

Apache-2.0 — see [LICENSE](LICENSE) and [NOTICE-LITE.md](NOTICE-LITE.md). The original code stays under the microG / MicroG RE Apache-2.0 licence; keep the origin notices and the name of AlbatrozX for the Lite part. `libpot.so` and the Morphe token API are **not** covered by Apache-2.0 and are not included here.

## Easy install and safety (beginners)

- **Android 10 and newer** are supported (the app's minimum is older, so Android 10+ works).
- Download the APK **only** from AlbatrozX's GitHub releases: Patch Manager Extended and MicroG RE Lite update from their respective GitHub repositories, linked by the built-in MicroG settings gateway.
- Android may show an "unknown source" or Play Protect warning: this is normal outside the Play Store. Nothing is bypassed: Android keeps its warnings and you confirm every install.
- Check the **SHA-256** fingerprint published with each release and AlbatrozX's stable signature before installing a file from anywhere else. Never download these apps from a third-party site.
- Independent unofficial project, not affiliated with Morphe, microG, Google or YouTube. Upstream licences are respected (see LICENSE / NOTICE). No patched YouTube is bundled or distributed.
- Beginner flow: "Tout préparer automatiquement" guides first install, the recommended version is selected automatically, downloading happens inside the app (guided window) and the downloaded file is picked up automatically to continue patching.

### Add-on declaration (since Lite 8.6, renamed in 8.7)

MicroG RE Lite declares its companion-app role inside its APK: meta-data `com.albatrozx.microg_re_lite.ROLE = companion-gms-service`, `COMPANION_FOR = patch-manager-extended` (ancien alias conservé / legacy alias kept : `COMPANION_FOR_ALIAS = morphe-manager-extended`), `API_VERSION = 1`, plus an Android description. No official generic Android companion/add-on flag exists: this is purely informative, with no permission and no system behaviour changed. Patch Manager Extended reads this declaration in its “Add-on information” drawer. Trust remains the package and certificate. Since Lite 8.7, the in-app “About MicroG RE Lite — licences” page also lists the origin and licences (AlbatrozX, Apache-2.0, closed `libpot.so` excluded).


## Simple beginner ecosystem

1. Install Patch Manager Extended first from AlbatrozX GitHub releases.
2. Open it and tap the automatic preparation button: it guides MicroG RE Lite setup, without PotHelper by default.
3. Choose the app to patch, keep the recommended version, download the original file without installing it, then return to patch.
4. If YouTube says MicroG is not recommended and the screen confirms MicroG RE Lite installed from Extended, tap Ignore. Otherwise, uninstall nothing and return to Extended.
5. Never disable Play Protect. If Android blocks a file as harmful, stop, delete it and download it again from AlbatrozX GitHub.

Independent project, not affiliated with Morphe, microG, ReVanced, Google or YouTube. The Morphe name is descriptive of the base; a full rename remains AlbatrozX's decision to validate. Closed `libpot.so` and the Morphe PoToken API are absent from Lite: playback may buffer or stop, official MicroG remains the complete PoToken option. MicroG 8.0.0 base: microG 0.3.19 security fixes are not confirmed present, prefer up-to-date official MicroG for sensitive use.

AlbatrozX signing certificate (Manager and Lite): `9421d43c86a4497bdd3b3d9fe89dcee35f39b18195b31ea5ad16621e31c7af5e`.
