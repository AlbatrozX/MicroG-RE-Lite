#!/usr/bin/env python3
"""MicroG RE Lite patch (text only, run in CI on a fresh upstream clone).

Layers, from the official-vs-RE comparison of 25 Dec 2026:
1. Hide the RE-added Huawei sign-in button (spoof_button) in AssistantActivity.
2. Drop the always-compiled HMS Maps dependency, mirroring upstream GmsCore
   where HMS is conditional. The huawei flavor itself is simply not built
   for the Samsung/default variant; its sources stay for upstream sync.
No signature handling is touched. libpot.so is closed Morphe code and must
not be redistributed by this fork; CI must exclude it and accept the
resulting PoToken limitation, or use the official signed MicroG instead.
"""
import os, pathlib, re, sys

# Version Lite : variable d'environnement du bot, sinon fichier VERSION à
# côté de ce script. Jamais de version codée en dur (périmée en silence).
LITE_VERSION = os.environ.get("LITE_VERSION", "").strip()
if not LITE_VERSION:
    _version_file = pathlib.Path(__file__).resolve().parent / "VERSION"
    LITE_VERSION = _version_file.read_text().strip() if _version_file.exists() else ""
if not re.fullmatch(r"\d+\.\d+", LITE_VERSION):
    print(f"ERREUR : LITE_VERSION invalide ou absente : {LITE_VERSION!r}", file=sys.stderr)
    raise SystemExit(1)

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

# Toute ancre disparue (casse upstream) est collectée puis fait échouer le
# script à la fin : le bot ne compile ni ne publie un Lite amputé en silence.
FAILURES = []

def patch(path, old, new):
    p = root / path
    if not p.exists():
        print(f"SKIP file missing: {path}")
        FAILURES.append(path)
        return False
    text = p.read_text()
    if old not in text:
        print(f"SKIP anchor missing: {path}")
        FAILURES.append(path)
        return False
    p.write_text(text.replace(old, new, 1))
    print(f"OK {path}")
    return True

def require(label, condition):
    print(("OK " if condition else "SKIP ") + label)
    if not condition:
        FAILURES.append(label)
    return condition

# 1. Huawei button: never show it, keep the view so layouts stay valid.
patch(
    "play-services-core/src/main/java/org/microg/gms/auth/login/AssistantActivity.java",
    "findViewById(R.id.spoof_button).setOnClickListener(v -> onHuaweiButtonClicked());",
    "findViewById(R.id.spoof_button).setVisibility(View.GONE); // Lite: no Huawei button",
)
patch(
    "play-services-core/src/main/java/org/microg/gms/auth/login/LoginActivity.java",
    "setSpoofButtonText(R.string.auth_huawei_button);",
    "setSpoofButtonText(null); // Lite: no Huawei button",
)

# 1b. Hide the HMS API-key preference (renderer not compiled, see below).
patch(
    "play-services-location/core/src/main/kotlin/org/microg/gms/location/ui/LocationPreferencesFragment.kt",
    'hmsApiKey = preferenceScreen.findPreference("pref_hms_api_key") ?: hmsApiKey',
    'hmsApiKey = preferenceScreen.findPreference("pref_hms_api_key") ?: hmsApiKey\n        hmsApiKey.isVisible = false // Lite: no HMS',
)

# 2. HMS Maps: do not compile the Huawei map renderer into the default APK.
patch(
    "play-services-core/build.gradle",
    "implementation project(':play-services-maps-core-hms')",
    "// Lite: HMS Maps not compiled (upstream GmsCore makes it conditional)",
)
# 3. App name: MicroG RE Lite (application label + launcher alias label).
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="gms_app_name" translatable="false">Morphe MicroG</string>',
    '<string name="gms_app_name" translatable="false">MicroG RE Lite</string>',
)

# 4. Opening links cleanup (25 Dec 2026, Samsung app-info screenshots):
# RE declares APPLICATION_PREFERENCES twice (MainSettingsActivity + the
# SettingsActivity alias, which also duplicates MAIN/DEFAULT). Samsung sends
# that intent unscoped, so manual opening shows a chooser with every app on
# the phone, then two identical "Paramètres MicroG" entries. Lite is an
# invisible service: keep one APPLICATION_PREFERENCES on MainSettingsActivity
# (single "Configurer" row in Android app-info), drop the alias duplicate.
# Settings stay reachable directly, single entry each: the app-info "Ouvrir"
# button (SettingsActivityInfo, category INFO), the system Settings entry
# (SettingsActivityLink, EXTRA_SETTINGS), Duo's explicit MainSettingsActivity
# component, and the x-gms-settings deep link. The alias component itself is
# kept exported so explicit component launches keep working.
manifest = "play-services-core/src/main/AndroidManifest.xml"
# Lite 8.4: keep exactly ONE APPLICATION_PREFERENCES (MainSettingsActivity) so Android
# app-info shows the single "Configurer dans MicroG RE Lite" row; alias duplicate removed below.
patch(
    manifest,
    """            android:targetActivity="org.microg.gms.ui.MainSettingsActivity">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <action android:name="android.intent.action.APPLICATION_PREFERENCES" />
                <category android:name="android.intent.category.DEFAULT" />
            </intent-filter>
        </activity-alias>""",
    """            android:targetActivity="org.microg.gms.ui.MainSettingsActivity">
            <!-- Lite: no intent-filter, explicit component only (was duplicate MAIN/APPLICATION_PREFERENCES) -->
        </activity-alias>""",
)

# 4b. Totally invisible (8.4): launcher alias forced disabled in manifest and
# the hide/show icon option removed from App settings, so there is no way to
# surface an icon. Settings stay reachable via Configurer / Ouvrir / Duo.
patch(
    manifest,
    'android:name="org.microg.gms.ui.SettingsActivityLauncher"\n            android:enabled="${launcherIconEnabled}"',
    'android:name="org.microg.gms.ui.SettingsActivityLauncher"\n            android:enabled="false"',
)
patch(
    "play-services-core/src/main/kotlin/org/microg/gms/ui/AppSettingsFragment.kt",
    "findPreference<SwitchPreferenceCompat>(PREF_HIDE_LAUNCHER_ICON)?.apply {",
    "findPreference<SwitchPreferenceCompat>(PREF_HIDE_LAUNCHER_ICON)?.apply { isVisible = false // Lite: always invisible, no icon option",
)
print("Lite patch done. Build only the default flavor, never the huawei flavor.")

# 5. Updater Lite (25 Dec 2026): stable channel only, no prerelease checkbox,
#    official-vs-Lite versions shown; section 6 points the feed at the
#    public Lite releases so the button downloads the signed Lite APK.
updater = "play-services-core/src/main/kotlin/org/microg/gms/ui/updater/AppUpdater.kt"
patch(
    updater,
    """    @JvmStatic
    fun includePrerelease(context: Context): Boolean =
        isDevBuild() || getPrereleasePref(context) == true""",
    """    @JvmStatic
    fun includePrerelease(context: Context): Boolean = false // Lite: stable official releases only, no prerelease option""",
)
patch(
    updater,
    """    fun persistDevChannelIfNeeded(context: Context) {
        if (!isDevBuild()) return""",
    """    fun persistDevChannelIfNeeded(context: Context) {
        return // Lite: never persist a dev channel
        @Suppress("UNREACHABLE_CODE") if (!isDevBuild()) return""",
)
patch(
    updater,
    """        if (isDevBuild()) {
            view.findViewById<android.view.View>(R.id.update_prerelease_row)
                .visibility = android.view.View.GONE
        }""",
    """        // Lite: prerelease checkbox removed entirely
        view.findViewById<android.view.View>(R.id.update_prerelease_row)
            .visibility = android.view.View.GONE""",
)
patch(
    updater,
    """        // Only a stable build can opt into the dev channel; on a dev build the channel is
        // forced by the version name, so the switch is left out to avoid an unchangeable toggle.
        if (isDevBuild()) {""",
    """        // Lite: no prerelease switch in the up-to-date dialog either.
        if (true) {""",
)
patch(
    updater,
    ".setMessage(activity.getString(R.string.update_up_to_date_message, update.version))",
    f""".setMessage(
                "Dernière version : MicroG RE Lite v" + update.version + ", basée sur MicroG RE officielle v" + update.baseVersion +
                    "\\n\\nAucune mise à jour Lite plus récente." +
                    "\\n\\nNOTE : Quand une nouvelle MicroG RE officielle stable sortira, les patchs Lite seront réappliqués, signés et publiés automatiquement."
            )""",
)
patch(
    updater,
    """            versionFrom.text = activity.getString(R.string.update_version_tag, BuildConfig.VERSION_NAME)
            versionTo.text = activity.getString(R.string.update_version_tag, u.version)""",
    f"""            versionFrom.text = "Ta version Lite {LITE_VERSION} (basée sur officielle v" + BuildConfig.VERSION_NAME + ")"
            versionTo.text = "Lite " + u.version + " (basée sur officielle v" + u.baseVersion + ')'""",
)
patch(
    updater,
    "val notes = u.releaseNotes?.let { renderReleaseNotes(it) }?.takeIf { it.isNotBlank() }",
    f"""val notes = "MicroG RE Lite : v" + u.version + ", basée sur MicroG RE officielle v" + u.baseVersion + " (mise à jour Lite basée sur cette version)" +
                "<br>Ta version : MicroG RE Lite {LITE_VERSION}, basée sur MicroG RE officielle v" + BuildConfig.VERSION_NAME +
                "<br>Mettre à jour télécharge l'APK Lite signée depuis GitHub : les patchs Lite sont réappliqués " +
                "sur la nouvelle base officielle, puis l'APK Lite signée s'installe par-dessus " +
                "(application complémentaire de Patch Manager Extended, par AlbatrozX). " +
                "(l'APK officiel seul ne peut pas mettre à jour Lite, signature différente).<br><br>" +
                (u.releaseNotes?.let {{ renderReleaseNotes(it) }} ?: "")""",
)
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="pref_update_summary">Check GitHub for a newer version.</string>',
    '<string name="pref_update_summary">Stable MicroG RE official releases only. Shows the official version and your Lite version; Lite patches are reapplied on the new base.</string>',
)
patch(
    "play-services-core/src/main/res/values-fr-rFR/strings.xml",
    '<string name="pref_update_summary">Vérifier sur GitHub si une version plus récente est disponible.</string>',
    '<string name="pref_update_summary">Versions stables officielles MicroG RE uniquement. Affiche la version officielle et ta version Lite ; les patchs Lite sont réappliqués sur la nouvelle base.</string>',
)
print("Lite updater patch done: stable only, no prerelease checkbox, official vs Lite versions.")

# 6. Public Lite updater (25 Dec 2026): check the public Lite release feed,
#    download the signed Lite APK from GitHub and hand it to the system
#    installer (existing runUpdateFlow: install permission, progress,
#    signature match check, installer). No token needed, repo is public.
patch(updater,
 'private const val RELEASE_JSON_URL = "https://raw.githubusercontent.com/MorpheApp/MicroG-RE/%s/microg-release.json"',
 'private const val RELEASE_JSON_URL = "https://raw.githubusercontent.com/AlbatrozX/MicroG-RE-Lite/main/lite-release.json" // Lite public feed')
patch(updater,'private const val USER_AGENT = "Morphe-MicroG-Updater"','private const val USER_AGENT = "MicroG-RE-Lite-Updater"')
patch(updater,'private const val WEBSITE_DOWNLOAD_URL = "https://morphe.software/microg"','private const val WEBSITE_DOWNLOAD_URL = "https://github.com/AlbatrozX/MicroG-RE-Lite/releases"')
patch(updater,'"Morphe MicroG v${update.version}"','"MicroG RE Lite v${update.version}"')
patch(updater,'        var version: String = ""','        var version: String = ""\n        var baseVersion: String = "" // Lite: official MicroG RE base version')
patch(updater,'version = normalizeVersion(releaseVersion)','version = normalizeVersion(releaseVersion)\n                baseVersion = normalizeVersion(root.get("base_version")?.asString ?: "")')
patch(updater,'return compareVersions(version, BuildConfig.VERSION_NAME) > 0',f'return compareVersions(version, "{LITE_VERSION}") > 0 // Lite: compare Lite revisions')
# fetchReleases: single public feed, stable only already enforced
patch(updater,'val branches = if (includePrerelease) listOf(STABLE_BRANCH, PRERELEASE_BRANCH) else listOf(STABLE_BRANCH)','val branches = listOf(STABLE_BRANCH) // Lite: one public stable feed')

# 7. Closed Morphe parts removed for public distribution (25 Dec 2026):
#    libpot.so may not be used/distributed by forks, and the Morphe API key
#    must be removed by forks (upstream NOTICE/README). Stub the Morphe
#    PoToken remote service to an empty token; classic microG PoToken stays.
for so in root.glob("**/libpot.so"):
    so.unlink(); print("removed closed", so.relative_to(root))
stub = """package org.microg.gms.potokens

import android.content.Context
import com.google.android.gms.potokens.PoTokenResultWrap

/**
 * Lite stub: the Morphe PoToken API and its closed native library are not
 * redistributable by forks, so Lite returns an empty token here. The classic
 * microG PoToken service remains available.
 */
class RemoteService(@Suppress("UNUSED_PARAMETER") context: Context) {
    suspend fun callPoToken(packageName: String, statement: String, inputData: ByteArray): ByteArray =
        PoTokenResultWrap().encode()

    suspend fun createLocalPoToken(packageName: String, inputData: ByteArray): ByteArray =
        PoTokenResultWrap().encode()
}
"""
(root/"play-services-core/src/main/kotlin/org/microg/gms/potokens/RemoteService.kt").write_text(stub)
print("Lite: Morphe PoToken API/libpot removed (closed, not redistributable)")

# 8. Monotonic versionCode: upstream code + Lite revision offset, so each
#    Lite release installs over the previous one.
major, minor = (LITE_VERSION.split(".") + ["0"])[:2]
offset = int(major) * 100 + int(minor)
bg = root / "build.gradle"
text = bg.read_text()
import re as _re
m = _re.search(r"def ourGmsVersionCode = (\d+)", text)
if m:
    bg.write_text(text.replace(m.group(0), f"def ourGmsVersionCode = {int(m.group(1)) + offset} // Lite {LITE_VERSION} offset"))
    print("Lite versionCode offset", offset)
else:
    require("versionCode anchor", False)

# 9. Lite 8.5 (AlbatrozX screenshots 25 Dec 2026):
# - App settings: remove Noir pur / Effet de flou rows, both forced ON;
#   Langue alone in General with full rounded single layout.
# - App-info: hide Ouvrir (INFO alias disabled + LauncherEntries never
#   re-enables it), keep Configurer (APPLICATION_PREFERENCES), Désinstaller
#   and Forcer l'arrêt are system buttons.
# - Patch Manager Extended association: if a sub-setting was opened from
#   Patch Manager Extended (DUO_RETURN extra, nom historique conservé), Back/top arrow on the entry
#   destination returns straight to the Manager and closes Lite; deeper pages go
#   back normally until the entry. Opened standalone, Lite stays autonomous.
import re as _re2
_prefs = root / "play-services-core/src/main/res/xml/preferences_app_settings.xml"
_t = _prefs.read_text()
_t = _t.replace('android:layout="@layout/preference_material_top"','android:layout="@layout/preference_material_single"',1)
for _key in ("pref_pure_black","pref_blur_effect","pref_hide_launcher_icon"):
    _t = _re2.sub(r'\s*<SwitchPreferenceCompat[^>]*android:key="'+_key+r'"[^>]*/>', '', _t, flags=_re2.S)
_prefs.write_text(_t)
require("app settings rows removed (Noir pur/Flou/icon)",
        all(k not in _t for k in ("pref_pure_black", "pref_blur_effect", "pref_hide_launcher_icon"))
        and "preference_material_single" in _t)
_theme = root / "play-services-core/src/main/kotlin/org/microg/gms/ui/ThemeOption.kt"
_tt = _theme.read_text()
_tt = _re2.sub(r"fun getEnabled\(context: Context\): Set<ThemeOption> = try \{.*?\} catch \(e: Exception\) \{.*?\n        \}\n", "fun getEnabled(context: Context): Set<ThemeOption> = entries.toSet() // Lite: Noir pur + Effet de flou always ON, rows removed", _tt, flags=_re2.S)
_theme.write_text(_tt)
require("ThemeOption forced ON (Noir pur + Effet de flou)", "entries.toSet()" in _tt)
patch(manifest,
      'android:name="org.microg.gms.ui.SettingsActivityInfo"\n            android:enabled="${infoEntryEnabled}"',
      'android:name="org.microg.gms.ui.SettingsActivityInfo"\n            android:enabled="false"')
patch("play-services-core/src/main/kotlin/org/microg/gms/ui/LauncherEntries.kt",
      "setEnabled(context, INFO, hidden)",
      "setEnabled(context, INFO, false) // Lite: no Ouvrir in app-info, Configurer only")
patch("play-services-core/src/main/kotlin/org/microg/gms/ui/LauncherEntries.kt",
      "if (isEnabled(context, INFO) != hidden) setEnabled(context, INFO, hidden)",
      "if (isEnabled(context, INFO)) setEnabled(context, INFO, false) // Lite: Ouvrir stays hidden")
_main = root / "play-services-core/src/main/java/org/microg/gms/ui/MainSettingsActivity.java"
_ms = _main.read_text()
if "managerEntryDestinationId" not in _ms:
    _ms = _ms.replace("import androidx.appcompat.widget.Toolbar;",
                      "import androidx.activity.OnBackPressedCallback;\nimport androidx.appcompat.widget.Toolbar;",1)
    _anchor = "    private AppBarConfiguration appBarConfiguration;"
    assert _anchor in _ms, "ancre MainSettingsActivity disparue (casse upstream)"
    _ms = _ms.replace(_anchor, _anchor + """
    // Lite: opened from Patch Manager Extended -> Back returns straight there.
    private int managerEntryDestinationId = 0;
    private boolean managerReturning = false;
    private boolean managerCallbackRegistered = false;
    private boolean managerReturnMode() {
        return getIntent().getBooleanExtra("com.albatrozx.morpheextendedduo.DUO_RETURN", false);
    }
    private void returnToManager() {
        if (managerReturning) return;
        managerReturning = true;
        Intent launch = getPackageManager().getLaunchIntentForPackage("com.albatrozx.morpheextendedduo");
        if (launch != null) {
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP);
            launch.putExtra("com.albatrozx.morpheextendedduo.DUO_TAB", "microg");
            startActivity(launch);
        }
        finishAndRemoveTask();
    }
    private void setupManagerReturn() {
        if (!managerReturnMode()) return;
        managerReturning = false;
        managerEntryDestinationId = getNavController().getCurrentDestination() != null
                ? getNavController().getCurrentDestination().getId() : 0;
        if (managerEntryDestinationId == getNavController().getGraph().getStartDestinationId()) { returnToManager(); return; }
        if (!managerCallbackRegistered) {
            managerCallbackRegistered = true;
            getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
                @Override public void handleOnBackPressed() { handleManagerBack(); }
            });
            getNavController().addOnDestinationChangedListener((controller, destination, arguments) -> {
                if (managerReturnMode() && destination.getId() == controller.getGraph().getStartDestinationId()) {
                    getWindow().getDecorView().post(this::returnToManager);
                }
            });
        }
    }
    private boolean handleManagerBack() {
        if (!managerReturnMode()) return false;
        NavController nav = getNavController();
        int current = nav.getCurrentDestination() != null ? nav.getCurrentDestination().getId() : 0;
        if (current == managerEntryDestinationId || current == nav.getGraph().getStartDestinationId()) {
            returnToManager(); return true;
        }
        if (!nav.navigateUp()) returnToManager();
        return true;
    }
""",1)
    _a2 = "        showDialogIfNeeded();\n        LauncherEntries.sync(this);"
    assert _a2 in _ms, "ancre showDialogIfNeeded/LauncherEntries disparue (casse upstream)"
    _ms = _ms.replace(_a2, _a2 + "\n        setupManagerReturn();",1)
    _old_up = """    public boolean onSupportNavigateUp() {
        return NavigationUI.navigateUp(getNavController(), appBarConfiguration) || super.onSupportNavigateUp();
    }"""
    assert _old_up in _ms, "ancre onSupportNavigateUp disparue (casse upstream)"
    _ms = _ms.replace(_old_up, """    public boolean onSupportNavigateUp() {
        if (managerReturnMode()) return handleManagerBack();
        return NavigationUI.navigateUp(getNavController(), appBarConfiguration) || super.onSupportNavigateUp();
    }""",1)
    _main.write_text(_ms); print("Lite Manager return gateway added")
print("Lite 8.5 patch done")

# 10. Lite 8.6, renomme en 8.7 : declaration add-on / application complementaire.
# Aucun flag Android officiel generique companion/add-on n'existe. Meilleur
# choix informatif sans casser ni bloquer : meta-data custom dans un
# namespace propre au projet (pas app.morphe.*) + android:description pour
# l'humain. Purement declaratif : aucune permission, aucun comportement
# systeme modifie, invisibilite conservee. Patch Manager Extended lit
# ROLE via GET_META_DATA ; la confiance reste package + certificat.
_mf = root / manifest
_mt = _mf.read_text()
if "com.albatrozx.microg_re_lite.ROLE" not in _mt:
    _meta = """        <!-- Lite: application complementaire (add-on) de Patch Manager Extended, declaration informative -->
        <meta-data android:name="com.albatrozx.microg_re_lite.ROLE" android:value="companion-gms-service" />
        <meta-data android:name="com.albatrozx.microg_re_lite.COMPANION_FOR" android:value="patch-manager-extended" />
        <meta-data android:name="com.albatrozx.microg_re_lite.COMPANION_FOR_ALIAS" android:value="morphe-manager-extended" />
        <meta-data android:name="com.albatrozx.microg_re_lite.API_VERSION" android:value="1" />
"""
    assert "</application>" in _mt, "ancre </application> disparue (casse upstream)"
    _mt = _mt.replace("</application>", _meta + "    </application>", 1)
    # android:description sur <application> si absent
    import re as _re3
    _m = _re3.search(r"<application\b[^>]*>", _mt, flags=_re3.S)
    assert _m, "balise <application> introuvable (casse upstream)"
    if "android:description" not in _m.group(0):
        _tag = _m.group(0).replace("<application", '<application\n        android:description="@string/gms_app_description"', 1)
        _mt = _mt[:_m.start()] + _tag + _mt[_m.end():]
    _mf.write_text(_mt); print("Lite add-on meta-data Patch Manager Extended + ancien alias")
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="gms_app_name" translatable="false">MicroG RE Lite</string>',
    '<string name="gms_app_name" translatable="false">MicroG RE Lite</string>\n    <string name="gms_app_description" translatable="false">Application complémentaire (add-on) de Patch Manager Extended : service MicroG RE Lite invisible, géré depuis Patch Manager Extended.</string>',
)
print("Lite add-on patch done")

# 11. Lite 8.7 : licences et origine visibles dans l'application.
# La page A propos listait les bibliotheques sans dire ce qu'est Lite, qui
# la publie, ni que libpot.so ferme est exclu. On ajoute ces entrees en
# tete de la meme liste existante (aucun ecran nouveau, aucun poids
# sensible), on renomme le titre A propos en Lite, et le lien GitHub des
# reglages pointe vers le depot Lite AlbatrozX au lieu du depot officiel.
_about = "play-services-core/src/main/java/org/microg/gms/ui/AboutFragment.java"
patch(
    _about,
    "    protected void collectLibraries(List<AbstractAboutFragment.Library> libraries) {\n",
    "    protected void collectLibraries(List<AbstractAboutFragment.Library> libraries) {\n"
    + f'        libraries.add(new AbstractAboutFragment.Library("com.albatrozx.microg_re_lite", "MicroG RE Lite {LITE_VERSION} — AlbatrozX", "Apache License 2.0 — application complémentaire de Patch Manager Extended ; libpot.so fermé exclu"));\n'
    + '        libraries.add(new AbstractAboutFragment.Library("app.morphe.android.gms", "MicroG RE (base officielle)", "Apache License 2.0, Morphe"));\n'
    + '        libraries.add(new AbstractAboutFragment.Library("org.microg.gms", "microG GmsCore", "Apache License 2.0, microG Project Team"));\n'
    + '        libraries.add(new AbstractAboutFragment.Library("com.albatrozx.patch_manager_extended", "Patch Manager Extended — AlbatrozX", "Application principale (ancien nom : Morphe Manager Extended)"));\n',
)
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="pref_about_title">About MicroG RE</string>',
    '<string name="pref_about_title">About MicroG RE Lite — licences</string>',
)
patch(
    "play-services-core/src/main/res/values-fr-rFR/strings.xml",
    '<string name="pref_about_title">À propos de MicroG RE</string>',
    '<string name="pref_about_title">À propos de MicroG RE Lite — licences</string>',
)
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="pref_about_summary" translatable="false">Version information and used libraries</string>',
    '<string name="pref_about_summary" translatable="false">Licences, origine et bibliothèques utilisées (AlbatrozX)</string>',
)
patch(
    "play-services-core/src/main/kotlin/org/microg/gms/ui/SettingsFragment.kt",
    'private const val PREF_GITHUB_URL = "https://github.com/MorpheApp/MicroG-RE"',
    'private const val PREF_GITHUB_URL = "https://github.com/AlbatrozX/MicroG-RE-Lite" // Lite: depot AlbatrozX',
)
patch(
    "play-services-core/src/main/res/values/strings.xml",
    '<string name="pref_github_summary">Source code repository</string>',
    '<string name="pref_github_summary">MicroG RE Lite source code (AlbatrozX)</string>',
)
patch(
    "play-services-core/src/main/res/values-fr-rFR/strings.xml",
    '<string name="pref_github_summary">Dépôt du code source</string>',
    '<string name="pref_github_summary">Code source MicroG RE Lite (AlbatrozX)</string>',
)
print("Lite 8.7 licences in-app patch done")

require("add-on meta-data complete",
        all(s in (root / manifest).read_text() for s in (
            "com.albatrozx.microg_re_lite.ROLE",
            "com.albatrozx.microg_re_lite.COMPANION_FOR",
            "com.albatrozx.microg_re_lite.API_VERSION", "patch-manager-extended",
            "com.albatrozx.microg_re_lite.COMPANION_FOR_ALIAS", "morphe-manager-extended",
            "gms_app_description")))
require("no libpot.so left", not list(root.glob("**/libpot.so")))
if FAILURES:
    print(f"ERREUR : {len(FAILURES)} patch(s) Lite en échec, publication interdite : {FAILURES}", file=sys.stderr)
    raise SystemExit(1)
print("Lite public patch done, version", LITE_VERSION)
