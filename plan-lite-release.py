#!/usr/bin/env python3
"""Décision du bot MicroG RE Lite : faut-il compiler et publier ?

Entrées (variables d'environnement) :
  EVENT_NAME      schedule | push | workflow_dispatch
  INPUT_VERSION   version Lite forcée (workflow_dispatch seulement, peut être vide)
  UPSTREAM_TAG    dernière release stable officielle MicroG RE (ex. 8.0.0)
  RELEASE_EXISTS  true si la release lite-v<version calculée> existe déjà
Fichiers lus : VERSION et lite-release.json (arguments optionnels).

Sorties sur stdout, format clé=valeur : upstream, base_version, lite_version,
build_needed, reason. Toute entrée incohérente fait échouer le script
(code 1) : le bot s'arrête visiblement au lieu de publier n'importe quoi.

Règles :
  - base officielle inchangée et release déjà publiée : aucun rebuild,
    aucun remplacement d'asset (push bot/docs compris). Pour publier un
    correctif de patch, augmenter VERSION d'abord.
  - nouvelle base stable officielle : version Lite mineure +1, build.
  - VERSION augmentée sans release correspondante : build.
  - workflow_dispatch avec version explicite : build forcé (remplacement
    volontaire assumé par AlbatrozX).
  - préversions officielles refusées : stable seulement.
"""
import json
import os
import re
import sys

LITE_RE = re.compile(r"^\d+\.\d+$")
BASE_RE = re.compile(r"^v?(\d+\.\d+\.\d+)$")


def fail(message):
    print(f"ERREUR plan Lite : {message}", file=sys.stderr)
    raise SystemExit(1)


def compute_lite(event, input_version, current, base, feed_base):
    if input_version:
        if not LITE_RE.match(input_version):
            fail(f"version Lite forcée invalide : {input_version!r} (format attendu : 8.7)")
        return input_version
    if not LITE_RE.match(current):
        fail(f"VERSION invalide : {current!r} (format attendu : 8.6)")
    if base != feed_base:
        major, minor = current.split(".")
        return f"{major}.{int(minor) + 1}"
    return current


def decide(event, input_version, current, base, feed_base, feed_version, release_exists):
    """Retourne (lite_version, build_needed, reason)."""
    lite = compute_lite(event, input_version, current, base, feed_base)
    if input_version:
        return lite, True, "version forcée manuellement"
    if base != feed_base:
        # Nouvelle base stable : build, même si une release du même numéro
        # existe déjà (publication partielle précédente à réparer : le feed
        # OTA n'avait pas été mis à jour).
        return lite, True, f"nouvelle base officielle stable {base} (feed : {feed_base})"
    if not release_exists:
        return lite, True, f"release lite-v{lite} absente"
    if feed_version != lite:
        return lite, True, f"feed OTA en retard ({feed_version} au lieu de {lite})"
    return lite, False, (
        f"base {base} inchangée et lite-v{lite} déjà publiée : "
        "aucun rebuild, aucun asset remplacé"
    )


def main(argv):
    lite_only = "--lite-only" in argv
    argv = [a for a in argv if a != "--lite-only"]
    version_file = argv[1] if len(argv) > 1 else "VERSION"
    feed_file = argv[2] if len(argv) > 2 else "lite-release.json"
    event = os.environ.get("EVENT_NAME", "")
    input_version = os.environ.get("INPUT_VERSION", "").strip()
    upstream = os.environ.get("UPSTREAM_TAG", "").strip()
    release_exists = os.environ.get("RELEASE_EXISTS", "false").strip().lower() == "true"

    match = BASE_RE.match(upstream)
    if not match:
        fail(f"tag officiel non stable ou invalide : {upstream!r} (stable seulement, ex. 8.0.0)")
    base = match.group(1)
    try:
        current = open(version_file).read().strip()
        feed = json.load(open(feed_file))
    except (OSError, ValueError) as exc:
        fail(f"lecture VERSION/feed impossible : {exc}")
    feed_base = str(feed.get("base_version", "")).strip()
    feed_version = str(feed.get("version", "")).strip()
    if not BASE_RE.match(feed_base):
        fail(f"base_version du feed invalide : {feed_base!r}")
    if not LITE_RE.match(feed_version):
        fail(f"version du feed invalide : {feed_version!r}")
    if event not in ("schedule", "push", "workflow_dispatch"):
        fail(f"événement inattendu : {event!r}")
    if input_version and event != "workflow_dispatch":
        fail("INPUT_VERSION réservé au lancement manuel")

    if lite_only:
        print(compute_lite(event, input_version, current, base, feed_base))
        return
    lite, needed, reason = decide(
        event, input_version, current, base, feed_base, feed_version, release_exists
    )
    print(f"upstream={upstream}")
    print(f"base_version={base}")
    print(f"lite_version={lite}")
    print(f"build_needed={'true' if needed else 'false'}")
    print(f"reason={reason}")


if __name__ == "__main__":
    main(sys.argv)
