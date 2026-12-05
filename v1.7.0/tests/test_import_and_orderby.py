import importlib
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import flask  # noqa: F401  (INEXJD/__init__.py imports the GUI, which needs flask)
except ImportError:  # pragma: no cover
    flask = None


@unittest.skipIf(flask is None, "flask is needed to import the INEXJD package")
class TestImportAndOrderBy(unittest.TestCase):
    def test_package_imports(self):
        # Used to fail: a syntax error in SQL/orderby.py, and an unconditional
        # `import msvcrt` / `import fcntl` that fails on one platform.
        importlib.import_module("INEXJD")

    def test_lock_modules_import_without_the_other_platform_module(self):
        for name in ("INEXJD.functions.getJsonContent", "INEXJD.functions.writeJsonContent"):
            importlib.import_module(name)

    def test_write_then_read_json(self):
        from INEXJD.functions.getJsonContent import getJsonContent
        from INEXJD.functions.writeJsonContent import writeJsonContent

        name = "zz_import_test_%d" % os.getpid()
        try:
            self.assertTrue(writeJsonContent([{"a": 1}], name))
            self.assertEqual(getJsonContent(name), [{"a": 1}])
        finally:
            import INEXJD.functions.writeJsonContent as w

            path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(w.__file__))), "Json", name + ".json")
            if os.path.exists(path):
                os.remove(path)

    def test_sort_by_multiple_orders_by_each_field(self):
        from INEXJD.SQL import orderby

        rows = [
            {"name": "b", "age": 30},
            {"name": "a", "age": 30},
            {"name": "c", "age": 25},
        ]
        keys = [{"field": "age", "reverse": True}, {"field": "name"}]
        with mock.patch.object(orderby, "getJsonContent", return_value=rows):
            result = orderby.sort_by_multiple("people", keys)
        self.assertEqual([r["name"] for r in result], ["a", "b", "c"])
        self.assertEqual([r["name"] for r in rows], ["b", "a", "c"], "input must not be reordered")


if __name__ == "__main__":
    unittest.main()
