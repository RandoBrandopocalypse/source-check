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
        sources = [p.read_text(encoding="utf-8") for p in sorted(SCRIPTS.glob("*.py")) if p.name != "source_check_config.py"]
        cfg = source_check_config.load_config(REPO / "source-check.config.yaml")

        def read_in_one_file(path):
            names = path.split(".")
            return any(all(re.search(r"""["']%s["']""" % re.escape(n), src) for n in names) for src in sources)

        unread = [k for k in leaf_keys(cfg) if not read_in_one_file(k)]
        self.assertFalse(
            unread,
            "These keys in source-check.config.yaml are not read by any file in scripts/ "
            "(every part of the key path, e.g. 'incinerator' and 'ledger_path', must appear as a quoted "
            "name in the same script). Delete them from source-check.config.yaml, or read them in code: "
            + ", ".join(unread))


if __name__ == "__main__":
    unittest.main()
