# Contributing

Thanks for your interest in `zcj-dev/agent-skills`! This repo hosts reusable engineering SOPs (SKILL.md) for AI coding agents: scraping-headless-ops, debug-root-cause, code-refactor-test. Contributions are welcome.

## How to contribute

1. **Fork** this repository to your own GitHub account.
2. Create a new branch from `main`: `git checkout -b your-change`.
3. Make your changes, then commit with a clear message (see [Commit style](#commit-style)).
4. Push the branch and open a Pull Request against `zcj-dev/agent-skills:main`.
5. Keep the PR focused on one topic.

## What is welcome

- Adding a new skill under `skills/<name>/SKILL.md` (frontmatter validated by CI)
- Fixing typos or unclear steps in an existing skill
- Improving `scripts/validate_skills.py` or tests
- Improving `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, or `.github/` templates

## What to avoid

- Do **not** commit real secrets, API keys, or credentials — skills contain none by design.
- Do **not** skip `python scripts/validate_skills.py` before opening a PR.
- Do **not** modify commit history belonging to other contributors without consent.

## Commit style

Use conventional commits where practical:

```
feat: add something new
fix: fix something broken
docs: documentation only changes
style: formatting
refactor: refactoring code
test: adding missing tests
chore: build process, auxiliary tools
```

Example: `feat(skills): add security-review skill`

## Code of conduct

This project follows the [Contributor Covenant Code of Conduct](./CODE_OF_CONDUCT.md). By participating, you agree to uphold it.

## License

By contributing to `zcj-dev/agent-skills`, you agree that your contributions will be licensed under the [MIT License](./LICENSE).

## Questions?

Open an [issue](https://github.com/zcj-dev/agent-skills/issues) or email `jzc181068@gmail.com`.
