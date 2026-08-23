# Классификация skills

Репозиторий сформирован из двух пользовательских каталогов:

- `~/.agents/skills`
- верхний уровень `~/.codex/skills`, кроме системных и vendor-каталогов

## Включено

| Skill | Исходная область | Причина включения |
|---|---|---|
| architecture-planner | `.agents/skills` | Локальный узкоспециализированный skill без vendor package metadata |
| backend-flow-tracer | `.agents/skills` | Локальный узкоспециализированный skill без vendor package metadata |
| docx-pipeline-inspector | `.agents/skills` | Локальный узкоспециализированный skill без vendor package metadata |
| elite-ui-reference-mode | `.agents/skills` | Персональный reference-driven workflow |
| repo-scout | `.agents/skills` | Персональный workflow анализа репозиториев |
| senior-backend-architect-mode | `.agents/skills` | Персональный backend/architecture workflow |
| tender-procurement-notion | `.codex/skills` | Персональный workflow закупок в Казахстане |
| llm-verifier-best-of-n | `.codex/skills` | Локально созданный skill для LLM-as-a-Verifier |

## Исключено

| Источник/skill | Причина исключения |
|---|---|
| `~/.codex/skills/.system` | Системные skills Codex/OpenAI |
| `~/.codex/plugins/cache` | Кэш установленных OpenAI и сторонних plugins |
| `codex-primary-runtime` | Runtime placeholder без `SKILL.md` |
| `cloudflare-deploy` | Готовый vendor/curated skill с лицензией и брендированными assets |
| `pdf` | Готовый дистрибутивный skill с лицензией и assets |
| `playwright` | Готовый Microsoft/OpenAI-distributed skill с лицензией и NOTICE |
| `playwright-interactive` | Готовый Microsoft/OpenAI-distributed skill с лицензией и NOTICE |

Классификация основана на расположении, структуре package, лицензиях,
брендированных assets и содержимом metadata. Она не является юридическим
заключением об авторстве.
