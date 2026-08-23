# Personal Codex Skills

Переносимый набор пользовательских skills для Codex. Системные skills,
plugin cache и готовые vendor-пакеты сюда намеренно не включены.

## Состав

- `architecture-planner`
- `backend-flow-tracer`
- `docx-pipeline-inspector`
- `elite-ui-reference-mode`
- `llm-verifier-best-of-n`
- `repo-scout`
- `senior-backend-architect-mode`
- `tender-procurement-notion`

Точная классификация и список исключений находятся в
[`manifest.json`](manifest.json) и [`PROVENANCE.md`](PROVENANCE.md).

## Установка на другом компьютере

```bash
git clone <URL-ВАШЕГО-РЕПОЗИТОРИЯ> ~/codex-personal-skills
cd ~/codex-personal-skills
python3 scripts/audit.py
python3 scripts/install.py
```

По умолчанию installer создаёт ссылки в `~/.agents/skills`. Это удобно: после
`git pull` Codex сразу видит обновлённые файлы. Если ссылки нежелательны или
недоступны, используйте копирование:

```bash
python3 scripts/install.py --copy
```

Для просмотра действий без изменений:

```bash
python3 scripts/install.py --dry-run
```

Можно указать другой каталог назначения:

```bash
python3 scripts/install.py --target /path/to/skills
```

Installer никогда не перезаписывает существующий skill. При коллизии он
останавливается и перечисляет конфликтующие пути. После установки перезапустите
Codex или откройте новую задачу, если skills не появились сразу.

## Зависимости

Этот репозиторий переносит инструкции, scripts и references самих skills, но не
копирует секреты, API-ключи, plugins, MCP servers или авторизации connectors.

Особые случаи:

- `llm-verifier-best-of-n` требует установленный пакет `llm-verifier` либо
  checkout `llm-as-a-verifier`, заданный через `LLM_VERIFIER_SOURCE` или
  `--source`. Для живой оценки нужен backend с token-level logprobs.
- `tender-procurement-notion` требует отдельно установленный и авторизованный
  Notion connector/plugin для операций с приватным workspace.

Не добавляйте в репозиторий `.env`, API-ключи или экспортированные credentials.

## Обновление и публикация

Проверка перед коммитом:

```bash
python3 scripts/audit.py
git status --short
```

После создания пустого репозитория на GitHub:

```bash
git remote add origin git@github.com:<USERNAME>/codex-personal-skills.git
git push -u origin main
```

Лицензия намеренно не назначена автоматически: набор содержит персональные
инструкции с неопределённой историей авторства. Перед публичной публикацией
нужно отдельно выбрать лицензию и подтвердить права на каждый skill.
=======
# Personal-codex-skills
Разработанные скилы для лучшей работы codex 
