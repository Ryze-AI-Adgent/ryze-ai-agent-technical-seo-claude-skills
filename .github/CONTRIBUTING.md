# Contributing

Thank you for helping make these technical SEO checks more accurate.

## Contributions that help most

1. **The skill misbehaved.** It gave a wrong number, skipped a check, invented a link, or did not start when you asked. Open an issue with the ["Wrong result" form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=wrong-result.yml). Tell us the agent and its version, the model, the skill version, your prompt word for word, and which files you gave it. Attach the export only after removing names, emails, account IDs and other personal data.
2. **Screaming Frog or Search Console changed a menu, report or column name.** Open an issue with the ["Platform changed" form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills/issues/new?template=platform-changed.yml) and the new path or a screenshot.
3. **A new check.** Open an issue first and describe the rule and its source (a platform's documentation link, or say it is a rule of thumb).

## What belongs here

Each skill works from exports and names the data it can pull through Ryze.

## Pull requests

- Keep each pull request to one change.
- If you change a threshold or a rule, include its source and update `tests/` so the expected result still matches.
- Every number in an example must come from the sample data.
- Use the skill's allowed links and the URLs supplied by the user.
- A change in `skills/` needs a new version (the same version in `.claude-plugin/plugin.json`, every version field in `.claude-plugin/marketplace.json`, `gemini-extension.json`, `connector/.claude-plugin/plugin.json` and each skill's `metadata.version`) and an entry in the [changelog](CHANGELOG.md). CI checks that these versions match.
- Links to GitHub point to the repository root or to `/blob/...`, never to `/tree/...`.
- AI-assisted pull requests are welcome if you have run the skill on the sample data yourself and checked the result.

## Releasing (maintainers)

1. Bump the version in all manifests (see above) and add a changelog entry.
2. Build the archive for Claude.ai by hand: zip the folder `skills/<skill>/` so that the archive holds `<skill>/SKILL.md` and `<skill>/references/`, and name it `<skill>.zip`. Include LICENSE and NOTICE inside the skill folder. Keep the same description in the archive and source.
3. Create the GitHub release from the CHANGELOG entry and attach `<skill>.zip`.

## Running the tests

See [tests/README.md](../tests/README.md). In short: run a skill on `tests/<skill>/input/`, compare with `tests/<skill>/expected.md`, and record the run in `tests/<skill>/runs.md`. The repository checks run locally with `python .github/scripts/validate_repo.py .`.

## Code of conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Issues are answered by the Ryze AI team.

Built and maintained by [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=readme_contributing).
