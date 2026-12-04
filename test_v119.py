import ast
import unittest
from pathlib import Path
from unittest.mock import Mock

class TestCarnet(unittest.TestCase):
    def test_carnet_notes_and_empty(self):
        tree = ast.parse(Path(__file__).with_name('app.py').read_text())
        branch = next(n for n in ast.walk(tree) if isinstance(n, ast.If) and ast.unparse(n.test) == "page == 'Carnet'")
        self.assertFalse(any(isinstance(n, ast.Expr) and isinstance(n.value, ast.IfExp) for n in ast.walk(branch)))
        code = compile(ast.Module(body=branch.body, type_ignores=[]), 'carnet', 'exec')
        for notes in ([], [{'date':'2026-12-03','type':'Devoir','score':10.0}]):
            st=Mock()
            exec(code, {'st':st, 'activity':__import__('activity_time'), 's':{'notes':notes,'homework':{}}})
            if notes:
                st.table.assert_called_once_with(notes)
                st.info.assert_not_called()
            else:
                st.info.assert_called_once_with('Aucune note pour le moment.')
                st.table.assert_not_called()
