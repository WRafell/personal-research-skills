"""Enforce the callable library and external CLI boundary."""

import ast
import json
from pathlib import Path

from scripts.commands.main import main

from __package__.experiment import ExperimentSettings, run

SOURCE = Path(__file__).resolve().parents[1] / "src"


def has_main_guard(tree: ast.Module) -> bool:
    return any(
        isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and isinstance(node.test.left, ast.Name)
        and node.test.left.id == "__name__"
        and any(isinstance(c, ast.Constant) and c.value == "__main__" for c in node.test.comparators)
        for node in tree.body
    )


def test_library_has_no_cli_entry_points() -> None:
    for path in (SOURCE / "__package__").rglob("*.py"):
        tree = ast.parse(path.read_text())
        assert not has_main_guard(tree), path
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                assert not (node.value.id == "sys" and node.attr == "argv"), path
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert node.name not in {"main", "parse_arguments"}, path
            if isinstance(node, ast.Import):
                assert all(
                    alias.name not in {"argparse", "click", "typer", "scripts"}
                    and not alias.name.startswith("scripts.")
                    for alias in node.names
                ), path
            if isinstance(node, ast.ImportFrom):
                assert node.module not in {"argparse", "click", "typer"}, path
                assert not node.module or not (node.module == "scripts" or node.module.startswith("scripts.")), path


def test_external_commands_have_main_guards() -> None:
    for path in (SOURCE.parent / "scripts" / "commands").rglob("*.py"):
        if path.name != "__init__.py":
            assert has_main_guard(ast.parse(path.read_text())), path


def test_main_writes_a_completed_record(tmp_path: Path) -> None:
    config = tmp_path / "config.json"
    config.write_text(json.dumps({"seed": 0}))
    main(["--config", str(config), "--run-root", str(tmp_path / "runs")])
    (record_path,) = (tmp_path / "runs").glob("*/record.json")
    assert json.loads(record_path.read_text())["status"] == "completed"


def test_library_is_callable_without_a_parser() -> None:
    assert run(ExperimentSettings(seed=7)).seed == 7
