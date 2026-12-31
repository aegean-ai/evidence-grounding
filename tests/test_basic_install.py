"""What a basic install, without the extras, does."""

import subprocess
import sys

BLOCKED = """
import sys
sys.modules["mcp"] = None  # what an environment without the mcp extra looks like
from kdb_tools.mcp import main
raise SystemExit(main(sys.argv[1:]))
"""


def run(*args):
    return subprocess.run([sys.executable, "-c", BLOCKED, *args], capture_output=True, text=True, check=False)


def test_okf_mcp_without_its_extra_says_what_to_install(tmp_path):
    out = run(str(tmp_path))
    assert out.returncode != 0
    assert "evidence-grounding[mcp]" in out.stdout + out.stderr and "Traceback" not in out.stderr


def test_okf_mcp_help_works_without_its_extra():
    assert run("--help").returncode == 0
