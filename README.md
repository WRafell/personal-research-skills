# personal-research-skills

Shared agent skills for research codebases (Claude Code and Codex).

## Install on a computer

```bash
git clone https://github.com/WRafell/personal-research-skills.git ~/agent-skills
mkdir -p ~/.claude/skills ~/.codex/skills
for d in ~/agent-skills/agent-skills/*/; do
  n=$(basename "$d")
  ln -sfn "$d" ~/.claude/skills/"$n"
  ln -sfn "$d" ~/.codex/skills/"$n"
done
```

Then load the skill index (when to use each skill) in every session:

```bash
grep -qxF '@~/agent-skills/CLAUDE.md' ~/.claude/CLAUDE.md 2>/dev/null \
  || printf '\n@~/agent-skills/CLAUDE.md\n' >> ~/.claude/CLAUDE.md
ln -sfn ~/agent-skills/AGENTS.md ~/.codex/AGENTS.md
```

Claude Code imports `CLAUDE.md` from the clone; Codex reads `AGENTS.md` through the link. Without
this step the skills are installed, but the agents see only their one-line descriptions, not the
rules for when to use them (for example, read the handoff log before work).

Update with `git -C ~/agent-skills pull`. The links make each skill and the index available in every
repository.

### Windows (Claude Code and Codex on Windows, from WSL)

Windows programs cannot follow WSL links, so copy the skills. Run again after each `git pull`:

```bash
W=/mnt/c/Users/<user>
for d in ~/agent-skills/agent-skills/*/; do
  n=$(basename "$d")
  rsync -a --delete "$d" "$W/.claude/skills/$n/"
  rsync -a --delete "$d" "$W/.codex/skills/$n/"
done
cp ~/agent-skills/CLAUDE.md "$W/.claude/agent-skills-index.md"
cp ~/agent-skills/AGENTS.md "$W/.codex/AGENTS.md"
```

The loop replaces only the folders of these skills; other skills (for example Codex `.system`) stay.
Once, add the line `@~/.claude/agent-skills-index.md` to `$W/.claude/CLAUDE.md`.

## Use in a project

Each project gives its own values (paths, time zone, clusters, environments) in its `AGENTS.md` or
`CLAUDE.md`. Project rules take precedence over these shared skills. See `AGENTS.md` for the skill index.
