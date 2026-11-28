"""Unit tests for the BERO repository integrity checker."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import yaml
from check_repo_integrity import BeroYamlLoader


class BeroYamlLoaderTests(unittest.TestCase):
    def test_duplicate_explicit_key_is_rejected(self):
        source = "esphome:\n  name: first\n  name: second\n"
        with self.assertRaises(yaml.constructor.ConstructorError):
            yaml.load(source, Loader=BeroYamlLoader)

    def test_explicit_key_can_override_merged_value(self):
        source = """
defaults: &defaults
  logger: true
  api: true
esphome:
  <<: *defaults
  logger: false
"""
        parsed = yaml.load(source, Loader=BeroYamlLoader)
        self.assertEqual(parsed["esphome"]["logger"], False)
        self.assertEqual(parsed["esphome"]["api"], True)

    def test_multiple_merge_sources_are_accepted(self):
        source = """
base_a: &base_a
  logger: true
base_b: &base_b
  api: true
esphome:
  <<: [*base_a, *base_b]
  name: bero-test
"""
        parsed = yaml.load(source, Loader=BeroYamlLoader)
        self.assertEqual(parsed["esphome"]["logger"], True)
        self.assertEqual(parsed["esphome"]["api"], True)
        self.assertEqual(parsed["esphome"]["name"], "bero-test")

    def test_duplicate_key_inside_merged_anchor_is_rejected(self):
        source = """
defaults: &defaults
  logger: true
  logger: false
esphome:
  <<: *defaults
"""
        with self.assertRaises(yaml.constructor.ConstructorError):
            yaml.load(source, Loader=BeroYamlLoader)

    def test_esphome_custom_tags_are_accepted(self):
        source = """
esphome:
  name: bero-test
wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
sensor:
  - platform: adc
    pin: GPIO32
    filters:
      - lambda: !lambda |-
          return x;
"""
        parsed = yaml.load(source, Loader=BeroYamlLoader)
        self.assertEqual(parsed["wifi"]["ssid"], "wifi_ssid")
        self.assertIn("return x;", parsed["sensor"][0]["filters"][0]["lambda"])


if __name__ == "__main__":
    unittest.main()
