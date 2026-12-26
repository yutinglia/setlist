# Contributing

Thank you for helping improve Setlist. It is maintained as a personal homelab
project, and focused changes with clear tests are easier to review than broad
rewrites.

Start with [README.md](README.md) (or
[README.zh-Hant.md](README.zh-Hant.md)), then read [AGENTS.md](AGENTS.md) for
the architecture rules that keep the updater and database safe.

## Development setup

The preferred setup is the Dev Container:

1. Open the repository in VS Code or Cursor.
2. Run **Dev Containers: Reopen in Container**.
3. Wait for the database migrations and dependency installation.
4. Open <http://localhost:5173>.

The API and UI start automatically. Background scraping is disabled by default.
Manual setup instructions are in [README.md](README.md#local-development-without-a-dev-container).

## Before changing code

- Check [PLAN.md](PLAN.md) and open GitHub issues for current scope and design
  decisions.
- Keep the existing FastAPI, Flyway, SQLAlchemy, yt-dlp, and React/Vite
  architecture unless a rewrite has been discussed first.
- Treat `db/migrations/` as the schema source of truth. Add a new Flyway
  migration instead of rewriting applied migrations.
- Run backend commands with `backend/` as the working directory.
- Use TypeScript 7 with the platform-specific optional packages installed by
  `npm ci`. For compiler upgrades, verify both generated code and the production
  image with `npm run build` in `frontend/` and
  `docker build -f frontend/Dockerfile .` at the repository root.
- Keep blocking yt-dlp calls off the async event loop.
- Preserve updater-owned transactions and the existing pacing/cooldown rules.
- Do not weaken administrator authorization, CSRF, trusted-proxy handling,
  guest limits, or credentialed CORS.

## Tests

For routine development, use the focused commands below so installed
dependencies and local caches can be reused. When changing a workflow,
Docker/Compose behavior, service containers, or another CI runner assumption,
[nektos/act](https://github.com/nektos/act) provides a closer local equivalent
to the pull-request workflow. With Docker running and `act` installed, run all
safe CI jobs from the repository root:

```bash
act pull_request -W .github/workflows/ci.yml
```

The checked-in `.actrc` uses a fuller Ubuntu runner image and runs jobs
sequentially to avoid Docker resource and port conflicts. To run only the job
affected by a change, add `-j security`, `-j backend`, or `-j frontend`.
Coverage summaries are still printed locally, while GitHub artifact upload
steps are skipped under `act` because its local artifact service is not fully
compatible with the pinned upload action.

`act` is a local preflight, not a replacement for protected GitHub-hosted CI.
Do not use it to run the release, dependency automation, or deployment
workflows: those depend on GitHub permissions, environment protections,
attestations, repository state, and production secrets that must not be passed
to a local runner.

Backend:

```bash
cd backend
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m ruff format --check .
python -m mypy .
python -m pytest --cov --cov-report=term-missing:skip-covered
```

Frontend:

```bash
cd frontend
npm ci
npm run lint -- --deny-warnings
npm run test:coverage
npx playwright install chromium
npm run test:e2e
npm run build
```

Repository checks:

```bash
python scripts/check_secrets.py
python scripts/check_code_quality.py
```

Run tests that are proportional to the change. Schema and repository changes
should be verified against PostgreSQL after all Flyway migrations. Before
opening a pull request, run the complete coverage commands: backend combined
statement/branch coverage and every frontend metric must remain at least 80%.
Hand-written source files are capped at 1,000 lines; split growing modules by
responsibility before they cross that boundary. Ruff also enforces production
function complexity, branch-count, and statement-count limits.
Run the focused browser E2E suite when navigation, authentication, or another
critical user journey changes. The exact measured scope and report locations
are documented in
[docs/COVERAGE.md](docs/COVERAGE.md).

## Pull requests

A useful pull request:

- explains the user-visible outcome and why it is needed;
- stays focused on one concern;
- includes tests for behavior changes;
- updates English, Traditional Chinese, and Japanese UI copy together;
- updates relevant Markdown and environment samples;
- calls out schema, configuration, or deployment changes;
- contains no generated caches, local databases, `.env`, or credentials.

Generated ORM models should match the migrations. Generated Paraglide and
TanStack Router output should match their source messages/routes.

## Security and privacy

Never commit API keys, database passwords, session secrets, administrator
password hashes used by a real deployment, cookies, or private user data.
Examples must use empty values or obvious placeholders.

Do not open a public issue containing an unpatched vulnerability or private
identity documents. Follow [SECURITY.md](SECURITY.md) instead.

## Copyright and removals

Corrections and removal requests are welcome. Include the affected public URL
and the requested change, but do not publish private verification material in
an issue. Setlist does not host the linked video or audio.

## License

The project is licensed under the [MIT License](LICENSE). By submitting a
contribution, you agree that it may be distributed under that license and
confirm that you have the right to contribute it.

Do not copy third-party code, fonts, media, or data into the repository unless
its license is compatible and all required notices are preserved.
