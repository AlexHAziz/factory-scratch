"""Demo test. Runs under `python3 -I`, so calc.py is loaded by path."""
import sys

# -I ignores PYTHONDONTWRITEBYTECODE, and the trusted command must stay `python3 -I check.py`,
# so the check itself turns bytecode writing off: no __pycache__ in the job checkout.
sys.dont_write_bytecode = True

import importlib.util  # noqa: E402
from pathlib import Path  # noqa: E402

spec = importlib.util.spec_from_file_location("calc", Path(__file__).with_name("calc.py"))
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)

assert calc.add(2, 3) == 5, "add(2, 3) should be 5, got %r" % (calc.add(2, 3),)
assert calc.add(-1, 1) == 0, "add(-1, 1) should be 0"
print("check.py: ok")
