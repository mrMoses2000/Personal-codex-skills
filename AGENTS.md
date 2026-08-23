# Repository instructions

- This repository contains only personal, non-system Codex skills.
- Do not vendor `.system`, plugin caches, credentials, or third-party skill
  bundles into `skills/`.
- Keep `manifest.json` synchronized with the directories under `skills/`.
- Preserve each skill directory as an independently installable unit with a
  valid `SKILL.md`.
- Run `python3 scripts/audit.py` after changing skills, installer behavior, or
  the manifest.
- Do not assign a repository-wide license until ownership and redistribution
  rights for every included skill are confirmed.
