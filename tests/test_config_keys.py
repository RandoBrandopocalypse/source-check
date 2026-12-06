"""Every key in source-check.config.yaml is read by a script.

A key that no script reads is a setting that does nothing. Agent-facing rules
belong in SKILL.md or references/, not in the config file.
"""
import re
import unittest

from _util import REPO, SCRIPTS

import source_check_config  # noqa: E402  (_util puts scripts/ on sys.path)


def leaf_keys(node, prefix=""):
    for key, value in node.items():
        path = f"{prefix}{key}"
        if isinstance(value, dict):
            yield from leaf_keys(value, path + ".")
        else:
            yield path


class ConfigKeysAreReadByCode(unittest.TestCase):
    def test_every_config_key_is_read_by_a_script(self):
        code = "\n".join(p.read_text(encoding="utf-8") for p in sorted(SCRIPTS.glob("*.py")))
        cfg = source_check_config.load_config(REPO / "source-check.config.yaml")
        unread = [k for k in leaf_keys(cfg)
                  if not re.search(r"""["']%s["']""" % re.escape(k.rsplit(".", 1)[-1]), code)]
        self.assertFalse(
            unread,
            "These keys in source-check.config.yaml are not read by any file in scripts/. "
            "Delete them from source-check.config.yaml, or read them in code: " + ", ".join(unread))


if __name__ == "__main__":
    unittest.main()
