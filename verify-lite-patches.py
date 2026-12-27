#!/usr/bin/env python3
"""Vérifie qu'un arbre MicroG RE patché Lite respecte toutes les règles AlbatrozX.

Usage : python3 verify-lite-patches.py <racine upstream patchée>
Code de sortie 1 si un seul point manque : le bot ne compile ni ne publie
un arbre où un patch Lite a silencieusement disparu (casse upstream).
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
failures = []


def read(path):
    p = root / path
    return p.read_text(errors="replace") if p.exists() else ""


def check(label, condition):
    print(("OK   " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


CORE = "play-services-core/src/main"
manifest = read(f"{CORE}/AndroidManifest.xml")
updater = read(f"{CORE}/kotlin/org/microg/gms/ui/updater/AppUpdater.kt")
strings = read(f"{CORE}/res/values/strings.xml")
strings_fr = read(f"{CORE}/res/values-fr-rFR/strings.xml")
app_settings_xml = read(f"{CORE}/res/xml/preferences_app_settings.xml")
app_settings_kt = read(f"{CORE}/kotlin/org/microg/gms/ui/AppSettingsFragment.kt")
theme = read(f"{CORE}/kotlin/org/microg/gms/ui/ThemeOption.kt")
main_settings = read(f"{CORE}/java/org/microg/gms/ui/MainSettingsActivity.java")
assistant = read(f"{CORE}/java/org/microg/gms/auth/login/AssistantActivity.java")
login = read(f"{CORE}/java/org/microg/gms/auth/login/LoginActivity.java")
location_prefs = read(
    "play-services-location/core/src/main/kotlin/org/microg/gms/location/ui/LocationPreferencesFragment.kt"
)
core_gradle = read("play-services-core/build.gradle")
root_gradle = read("build.gradle")
remote_service = read(f"{CORE}/kotlin/org/microg/gms/potokens/RemoteService.kt")


def component_disabled(name):
    return bool(
        re.search(
            re.escape(f'android:name="{name}"') + r'[^>]*android:enabled="false"',
            manifest,
            re.S,
        )
    )


# Invisible : pas d'icône, pas d'option pour la faire revenir.
check("alias lanceur désactivé (aucune icône)",
      component_disabled("org.microg.gms.ui.SettingsActivityLauncher"))
check("option icône retirée des réglages",
      "always invisible, no icon option" in app_settings_kt
      and "pref_hide_launcher_icon" not in app_settings_xml)
# Une seule entrée Configurer, pas de bouton Ouvrir.
check("une seule APPLICATION_PREFERENCES (Configurer)",
      manifest.count("android.intent.action.APPLICATION_PREFERENCES") == 1)
check("alias Ouvrir désactivé (SettingsActivityInfo)",
      component_disabled("org.microg.gms.ui.SettingsActivityInfo"))
check("LauncherEntries ne réactive jamais Ouvrir",
      "Lite: no Ouvrir in app-info, Configurer only" in
      read(f"{CORE}/kotlin/org/microg/gms/ui/LauncherEntries.kt"))
# Huawei / HMS absents.
check("bouton Huawei masqué (AssistantActivity)",
      "Lite: no Huawei button" in assistant and "spoof_button).setVisibility(View.GONE)" in assistant)
check("texte Huawei retiré (LoginActivity)", "setSpoofButtonText(null)" in login)
check("préférence clé HMS masquée", "hmsApiKey.isVisible = false" in location_prefs)
check("HMS Maps non compilé",
      "Lite: HMS Maps not compiled" in core_gradle
      and "implementation project(':play-services-maps-core-hms')" not in core_gradle)
# Déclaration add-on.
check("meta-data add-on ROLE/COMPANION_FOR/API_VERSION",
      all(s in manifest for s in (
          "com.albatrozx.microg_re_lite.ROLE",
          "com.albatrozx.microg_re_lite.COMPANION_FOR",
          "com.albatrozx.microg_re_lite.API_VERSION")))
check("COMPANION_FOR Patch Manager Extended + ancien alias",
      'COMPANION_FOR" android:value="patch-manager-extended"' in manifest
      and 'COMPANION_FOR_ALIAS" android:value="morphe-manager-extended"' in manifest)
check("description Patch Manager Extended",
      "Patch Manager Extended" in strings and "de Morphe Manager Extended" not in strings)
check("description add-on (manifest + string)",
      "gms_app_description" in manifest and 'name="gms_app_description"' in strings)
check("nom d'application MicroG RE Lite", ">MicroG RE Lite</string>" in strings)
# Noir pur / Effet de flou forcés, lignes absentes ; Langue arrondie seule.
check("lignes Noir pur / Effet de flou absentes",
      "pref_pure_black" not in app_settings_xml and "pref_blur_effect" not in app_settings_xml)
check("Noir pur + Effet de flou forcés activés",
      "entries.toSet()" in theme and "Lite: Noir pur + Effet de flou always ON" in theme)
check("Langue en bloc arrondi unique", "preference_material_single" in app_settings_xml)
# Retour direct vers Patch Manager Extended.
check("retour Manager (DUO_RETURN + fermeture Lite)",
      "com.albatrozx.morpheextendedduo.DUO_RETURN" in main_settings
      and "returnToManager" in main_settings and "finishAndRemoveTask" in main_settings)
# Updater : stable seulement, feed Lite, texte à jour exact en 3 paragraphes dynamiques.
check("stable seulement, pas d'option préversion",
      "Lite: stable official releases only, no prerelease option" in updater
      and "update_prerelease_row" in updater)
check("feed OTA Lite public",
      "raw.githubusercontent.com/AlbatrozX/MicroG-RE-Lite/main/lite-release.json" in updater)
check("titre « Vous êtes à jour » présent",
      "Vous êtes à jour" in strings_fr)
check("texte à jour : 3 paragraphes dynamiques exacts",
      all(s in updater for s in (
          '"Dernière version : MicroG RE Lite v" + update.version',
          '"\\n\\nAucune mise à jour Lite plus récente."',
          '"\\n\\nNOTE : Quand une nouvelle MicroG RE officielle stable sortira, '
          'les patchs Lite seront réappliqués, signés et publiés automatiquement."',
          "update.baseVersion")))
check("comparaison des versions Lite (pas la base officielle)",
      bool(re.search(r'compareVersions\(version, "\d+\.\d+"\)', updater)))
check("accents français dans les notes de mise à jour",
      "Mettre à jour télécharge" in updater and "mettre a jour" not in updater)
# Licences et origine dans l'application (8.7).
about = read(f"{CORE}/java/org/microg/gms/ui/AboutFragment.java")
settings_fragment = read(f"{CORE}/kotlin/org/microg/gms/ui/SettingsFragment.kt")
check("licences in-app : Lite AlbatrozX, base officielle, microG, Patch Manager",
      all(s in about for s in (
          "MicroG RE Lite", "AlbatrozX", "Patch Manager Extended",
          "MicroG RE (base officielle)", "microG GmsCore",
          "libpot.so fermé exclu", "Apache License 2.0")))
check("titre À propos Lite + licences (EN et FR)",
      "About MicroG RE Lite — licences" in strings
      and "À propos de MicroG RE Lite — licences" in strings_fr
      and "Licences, origine et bibliothèques utilisées (AlbatrozX)" in strings)
check("lien GitHub des réglages vers le dépôt Lite AlbatrozX",
      "https://github.com/AlbatrozX/MicroG-RE-Lite" in settings_fragment
      and "Code source MicroG RE Lite (AlbatrozX)" in strings_fr)
check("texte de mise à jour : Patch Manager Extended par AlbatrozX",
      "application complémentaire de Patch Manager Extended, par AlbatrozX" in updater)
# PoToken Morphe fermé exclu.
check("aucun libpot.so dans l'arbre", not list(root.glob("**/libpot.so")))
check("stub PoToken Lite présent", "Lite stub" in remote_service)
closed_refs = []
for p in (root / CORE).rglob("*.kt"):
    text = p.read_text(errors="replace")
    if any(s in text for s in ("microg_token", "X-Morphe-Key", 'loadLibrary("pot")')):
        closed_refs.append(str(p.relative_to(root)))
check("aucune référence API PoToken Morphe fermée", not closed_refs)
# VersionCode croissant.
check("offset versionCode Lite", "offset" in root_gradle and "Lite" in root_gradle
      and bool(re.search(r"def ourGmsVersionCode = \d+ // Lite \d+\.\d+ offset", root_gradle)))

if failures:
    print(f"\n{len(failures)} vérification(s) en échec : publication interdite.")
    raise SystemExit(1)
print("\nToutes les vérifications Lite passent.")
