import ast, unittest
from datetime import date
from pathlib import Path
from calendar_view import calendar_html,today_label

class CalendarDashboardTests(unittest.TestCase):
 def test_today_unique(self):
  today=date(2026,12,4)
  result=calendar_html(today,today,[])
  self.assertEqual(result.count('aria-current="date"'),1)
  self.assertIn('4 🏫<span>Aujourd’hui</span>',result)
  self.assertIn('Vendredi 4 décembre 2026',today_label(today,[]))
 def test_other_month(self):
  self.assertNotIn('aria-current="date"',calendar_html(date(2027,1,1),date(2026,12,4),[]))
 def test_holiday_focus(self):
  today=date(2026,12,25)
  self.assertIn('class="rest today"',calendar_html(today,today,[]))
  self.assertIn('25 🎄<span>Aujourd’hui</span>',calendar_html(today,today,[]))
 def test_dashboard_only_school(self):
  tree=ast.parse(Path(__file__).with_name('app.py').read_text())
  nodes=[n for n in tree.body if isinstance(n,ast.If) and ast.unparse(n.test)=="page == 'Mon école'"]
  self.assertTrue(any(sum(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='metric' for n in ast.walk(b))==5 for b in nodes))
  self.assertFalse(any(isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and n.value.func.attr=='metric' for n in tree.body))
 def test_timer_compact_other_pages(self):
  tree=ast.parse(Path(__file__).with_name('app.py').read_text())
  f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='study_panel')
  guard=next(i for i,n in enumerate(f.body) if isinstance(n,ast.If) and ast.unparse(n.test)=="page != 'Mon école'")
  self.assertIsInstance(f.body[guard].body[-1],ast.Return)
  self.assertIsInstance(f.body[guard+1],ast.With)
