#!/usr/bin/env python3
"""Simulations du bot MicroG RE Lite, sans réseau ni compilation.

Lancer : python3 -m unittest discover -s tests -v
"""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


plan = load("plan-lite-release")


class TestPlan(unittest.TestCase):
    def decide(self, **kw):
        base = dict(event="schedule", input_version="", current="8.6",
                    base="8.0.0", feed_base="8.0.0", feed_version="8.6",
                    release_exists=True)
        base.update(kw)
        return plan.decide(**base)

    def test_schedule_base_inchangee_aucun_rebuild(self):
        lite, needed, _ = self.decide()
        self.assertEqual((lite, needed), ("8.6", False))

    def test_push_bot_docs_ne_remplace_pas_asset_publie(self):
        lite, needed, _ = self.decide(event="push")
        self.assertEqual((lite, needed), ("8.6", False))

    def test_nouvelle_base_stable_mineure_plus_un(self):
        lite, needed, _ = self.decide(base="8.1.0")
        self.assertEqual((lite, needed), ("8.7", True))

    def test_nouvelle_base_retry_meme_numero_si_echec(self):
        # VERSION/feed inchangés après un échec : même numéro retenté.
        lite, needed, _ = self.decide(base="8.1.0", release_exists=True)
        self.assertEqual((lite, needed), ("8.7", True))

    def test_version_augmentee_sans_release_build(self):
        lite, needed, _ = self.decide(event="push", current="8.7", release_exists=False)
        self.assertEqual((lite, needed), ("8.7", True))

    def test_feed_en_retard_repare(self):
        lite, needed, _ = self.decide(feed_version="8.5")
        self.assertEqual((lite, needed), ("8.6", True))

    def test_dispatch_version_forcee_build(self):
        lite, needed, _ = self.decide(event="workflow_dispatch", input_version="8.6")
        self.assertEqual((lite, needed), ("8.6", True))

    def test_dispatch_auto_sans_changement_aucun_rebuild(self):
        lite, needed, _ = self.decide(event="workflow_dispatch")
        self.assertEqual((lite, needed), ("8.6", False))

    def test_version_forcee_invalide_refusee(self):
        with self.assertRaises(SystemExit):
            self.decide(event="workflow_dispatch", input_version="8.6; rm -rf /")


class TestPlanCli(unittest.TestCase):
    def run_plan(self, env, version="8.6\n", feed=None):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            (tmp / "VERSION").write_text(version)
            (tmp / "lite-release.json").write_text(json.dumps(
                feed or {"version": "8.6", "base_version": "8.0.0"}))
            full_env = dict(os.environ, EVENT_NAME="schedule", INPUT_VERSION="",
                            UPSTREAM_TAG="8.0.0", RELEASE_EXISTS="true")
            full_env.update(env)
            return subprocess.run(
                [sys.executable, str(ROOT / "plan-lite-release.py"),
                 str(tmp / "VERSION"), str(tmp / "lite-release.json")],
                capture_output=True, text=True, env=full_env)

    def test_preversion_officielle_refusee(self):
        result = self.run_plan({"UPSTREAM_TAG": "8.1.0-dev.1"})
        self.assertEqual(result.returncode, 1)

    def test_feed_sans_base_refuse(self):
        result = self.run_plan({}, feed={"version": "8.6"})
        self.assertEqual(result.returncode, 1)

    def test_sortie_machine(self):
        result = self.run_plan({"UPSTREAM_TAG": "v8.1.0"})
        self.assertEqual(result.returncode, 0)
        self.assertIn("lite_version=8.7", result.stdout)
        self.assertIn("build_needed=true", result.stdout)


class TestPatchFailureModes(unittest.TestCase):
    def test_arbre_vide_echec_visible(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, LITE_VERSION="8.6")
            result = subprocess.run(
                [sys.executable, str(ROOT / "patch-microg-lite.py"), tmp],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(result.returncode, 0)

    def test_version_absente_refusee(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {k: v for k, v in os.environ.items() if k != "LITE_VERSION"}
            # VERSION du dépôt existe à côté du script : 8.6, donc pas d'erreur
            # de version ; l'arbre vide doit quand même échouer.
            result = subprocess.run(
                [sys.executable, str(ROOT / "patch-microg-lite.py"), tmp],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("LITE_VERSION invalide", result.stderr)

    def test_verify_arbre_vide_echec(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, str(ROOT / "verify-lite-patches.py"), tmp],
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("FAIL", result.stdout)


if __name__ == "__main__":
    unittest.main()
