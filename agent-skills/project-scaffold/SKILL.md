---
name: project-scaffold
description: Set up a new Python research repository from the bundled template, with callable source, external commands, reproducible run records, and a project environment.
---

# Project scaffold

Use for a new repository or empty project directory. Use the existing launcher
and configs for new experiments in an established repository.

1. Resolve the path, project and package names, question, Python version, and
   environment preference. Record optional project settings such as time zone,
   remote targets, and precision when known. Report unspecified project values
   without inventing them.
2. From the skill directory, run `python3 scripts/scaffold.py --help`. Render
   the packaged template into the new or empty destination. Use a valid Python
   package name. Preserve a pre-existing empty Git repository.
3. Create the selected uv or conda environment with the setup in the generated
   README. Follow `cluster-ssh-execution` on managed servers. Keep scheduler
   configuration in launch files and imports safe.
4. From the generated root, run Ruff, Pyrefly, the existing pytest suite, and
   `python -m scripts.commands.main --config configs/example.json` in the
   project environment. Verify completion and the run record. Record the new
   environment and checks in the handoff. Stop with the usable project and
   any missing inputs or failed checks.
