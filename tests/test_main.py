from datetime import date
from pathlib import Path
import runpy

import main
import pytest


def test_main_prints_approved_demo_and_remaining_balance(capsys):
    result = main.main(today=date(2026, 1, 1))

    output = capsys.readouterr().out
    assert result == 0
    assert "'status': 'APPROVED'" in output
    assert "Remaining balance: 17" in output


def test_main_uses_current_date_when_no_date_is_supplied(monkeypatch, capsys):
    class FixedDate(date):
        @classmethod
        def today(cls):
            return cls(2026, 1, 1)

    monkeypatch.setattr(main, "date", FixedDate)

    assert main.main() == 0
    assert "Remaining balance: 17" in capsys.readouterr().out


def test_running_script_exits_successfully(capsys):
    script = Path(__file__).parents[1] / "main.py"

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    assert exit_info.value.code == 0
    assert "'status': 'APPROVED'" in capsys.readouterr().out
