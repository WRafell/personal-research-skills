# Research skills library

A human-led research library for Claude Code and Codex. The [skill index and
authority rules](AGENTS.md) are shared. Consuming projects supply their own
paths, environments, schemas, and scientific protocols.

## Approved baseline

The 2026-12-15 redesign is the baseline for the ten-skill library. It separates
research judgment, execution, and reporting, and replaces the retired names
listed below. All ten skills passed validation and were discovered in both
clients. These checks establish compatibility. Effectiveness remains to be
assessed through research use.

`grilling` was added on 2026-12-29 as an eleventh skill. It is a copy of
Matt Pocock's MIT-licensed skill, in the ystack version. See its
[notice](agent-skills/grilling/NOTICE.md).

## Install

Clone the repository. On Unix, run this from the clone. Use one Codex skill
root per installation. Current Codex uses `~/.agents/skills`. If your client
uses the older `~/.codex/skills` layout, use that path instead.

```sh
repo=$(pwd -P)
for root in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$root"
  for source in "$repo"/agent-skills/*/SKILL.md; do
    skill=${source%/SKILL.md}
    target="$root/${skill##*/}"
    if [ ! -e "$target" ] && [ ! -L "$target" ]; then
      ln -s "$skill" "$target"
    fi
  done
done
```

Keep existing client instructions. For Claude Code, add an import of the clone's
`CLAUDE.md` to the user or project `CLAUDE.md`. For Codex, link the clone's
`AGENTS.md` as the user `AGENTS.md` if absent, or merge the index and authority
rules into your existing instructions. Check any skipped skill names for a
collision or an old link.

For native Windows clients from WSL, copy each skill directory to the matching
Windows user skill root instead of linking. Refresh those copies on update.
Copy the index to a Windows-readable location and apply the same client
instructions there. Claude can import the copied `AGENTS.md` directly.
Do not overwrite a directory or instruction file owned by another library.

## Migrate an existing installation

| Retired name | Use instead |
|---|---|
| `coding-style`, `karpathy-guidelines`, `proof-of-concept`, `research-code-maps` | `research-engineering` |
| `research-notes`, `research-digest`, `html-research-reports` | `research-reporting` |
| `writing-skill` / `asd-ste100` | `scientific-writing` with an explicit ASD-STE100 request |

After updating, check both clients' skill roots and project instruction files.
Remove obsolete links **only if they point into this library**. Move confirmed
old copies outside every skill root before installing their replacements.
If moving from `~/.codex/skills` to `~/.agents/skills`, also remove this
library’s links for retained names from the old root to avoid duplicates.
Replace old skill names in project instructions. Keep custom skills and
existing research artifacts. Restart the clients and confirm each new name
appears once. The copy procedure also applies on Windows.

Client references: [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) and [Claude Code imports](https://code.claude.com/docs/en/memory#import-additional-files).
