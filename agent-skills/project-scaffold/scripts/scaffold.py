"""Render the packaged research project into an empty destination."""

import argparse
import keyword
import re
import shlex
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "template"
PLACEHOLDER = re.compile(
    r"__(package|project|question|clusters|timezone|envsetup|envsummary)__"
)


def render(destination: Path, replacements: dict[str, str]) -> None:
    """Render known template files and refuse to overwrite project files."""
    destination = destination.resolve()
    if destination.exists() and (
        not destination.is_dir()
        or any(path.name != ".git" for path in destination.iterdir())
    ):
        raise ValueError(f"Destination must be empty except for .git: {destination}")

    destination.mkdir(parents=True, exist_ok=True)
    for source in sorted(TEMPLATE.rglob("*")):
        relative = source.relative_to(TEMPLATE)
        if "__pycache__" in relative.parts or source.suffix == ".pyc":
            continue
        parts = tuple(
            replacements["package"] if part == "__package__" else part
            for part in relative.parts
        )
        target = destination.joinpath(*parts)
        if relative == Path("gitignore"):
            target = destination / ".gitignore"
        if source.is_dir():
            target.mkdir(exist_ok=True)
        else:
            text = source.read_text(encoding="utf-8")
            rendered = PLACEHOLDER.sub(lambda match: replacements[match[1]], text)
            with target.open("x", encoding="utf-8") as handle:
                handle.write(rendered)


def main(argv: list[str] | None = None) -> None:
    """Read user-supplied project settings and render without installing dependencies."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--project", required=True, help="Python distribution name")
    parser.add_argument("--package", required=True, help="Python import name")
    parser.add_argument("--question", required=True)
    parser.add_argument("--environment", choices=("uv", "conda"), required=True)
    parser.add_argument("--python", default="3.11")
    parser.add_argument("--conda-name")
    parser.add_argument("--timezone", default="TBD")
    parser.add_argument("--clusters", default="TBD")
    args = parser.parse_args(argv)

    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?", args.project):
        parser.error("--project must be a valid distribution name")
    if (
        not args.package.isascii()
        or not args.package.isidentifier()
        or keyword.iskeyword(args.package)
        or args.package == "scripts"
    ):
        parser.error("--package must be a valid Python import name")
    if (
        not re.fullmatch(r"3\.\d+(?:\.\d+)?", args.python)
        or int(args.python.split(".")[1]) < 11
    ):
        parser.error("--python must be Python 3.11 or newer")

    if args.environment == "uv":
        setup = f'uv venv --python {args.python} .venv\nsource .venv/bin/activate\nuv pip install -e ".[dev]"'
        summary = "uv environment at `.venv`"
    else:
        name = args.conda_name or args.project
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name):
            parser.error("--conda-name must be a valid environment name")
        quoted = shlex.quote(name)
        setup = f'conda create -n {quoted} python={args.python}\nconda activate {quoted}\npip install -e ".[dev]"'
        summary = f"conda environment `{name}`"

    try:
        render(
            args.destination,
            {
                "project": args.project,
                "package": args.package,
                "question": args.question,
                "clusters": args.clusters,
                "timezone": args.timezone,
                "envsetup": setup,
                "envsummary": summary,
            },
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
