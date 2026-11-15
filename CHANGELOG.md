# Changelog

All notable changes to Fluent will be documented in this file.

## [Unreleased] — content: English A1 round (2026-11-15)

Content only — no core changes; deploy is a plain rsync (docs/MIGRACIO-LLVM.md).

- **A1 grammar (all `[extra]`, no bar change):** `a1.prepositions_place` (in/on/under/behind/in
  front of/next to/above/below/between/opposite/on the left/on the right — 24 bank items + Flash
  drill `24-prepositions-place`), `a1.there_was_were` (probe of the past; 14 items), and
  `a1.comparatives` — promoted from `a2.comparatives_superlatives` (bank never seen by a learner)
  with 12 new items for the adjectives that were missing (short, old, large, modern, boring,
  scary + superlatives) + Flash drill `25-comparatives-super`.
- **A1 vocabulary:** the 8 Flash `competence` ids that pointed at nothing now exist in
  `en-A1.md` (`vocab_home/animals/verbs/time/places_transport/jobs/body/weather_nature`) with
  20 bank items each; the new `a1.vocab_places_town` (32 town places) with a bank and the Flash
  list `13-places-town`; `06-adjectives`/`10-clothes_colors` re-pointed to the existing
  `a1.vocab_colors_adjectives` / `a1.vocab_clothes`.
- **`a1.there_is_are`:** `How many … are there?` in the Forms + 5 bank items.
- **A2:** `a2.prepositions_time_place` gains the missing place prepositions in Forms/Tags + 10
  bank items; comparatives leave A2 (listed in Retirades). `en-A1.md` v2 (36 competences,
  `checkpoint_items: 33`), `en-A2.md` v3.
- **New test `tests/test_content_maps.py`:** every Flash `competence` exists in its level md;
  bank files are exactly the level's competences. A1 Flash is now 19 lists (`flash_share: 80`
  asks 16 closed, was 13). All new bank items are `validated` (they are served — see
  `hooks/bank.py load_bank`), pending the teacher's 10 % sample to flip them `reviewed`.

## [0.6.0] — 2026-10-07

The unified core: one engine, two domains (`language|math`), and the plan for
more. This release is the fork's whole WP0–WP5.2 arc landed as a product.

### Added

- **Domains** (WP5.2): `config/domain.json` (the manifest — the single place
  that knows a domain), `hooks/domain.py` (the resolver), `server/src/domain-
  language.ts` (the language machinery, restored and gated), the `fluent-*`
  tutor layer (11 skills + 10 commands), `rules-math.md`/`rules-language.md`.
  A future domain plugs in with one manifest entry + its dirs
  (`docs/CORE-AND-DOMAINS.md` has the checklist).
- **Precisió per pas** (WP4.1): `computed.steps_precision` in `read-db.py`
  (ok-rate per step position over real attempts + calculation fluency from the
  v2 score bands) and the panel section in `web/app.js`.
- **`language` e2e scenario** (verified 4/4 live: fluent commands load, a
  `grammar`/`vocabulary` record lands, the language curriculum resolves,
  `fluent-review` opens the lesson).
- Docs: `docs/CORE-AND-DOMAINS.md` (the contract), `docs/RUNNING.md` (the
  operational map: dirs, homes, ports per learner, the test recipe, the git
  state), `docs/MIGRACIO-LLVM.md` WP5.2 addendum.

### Fixed (the WP5.1 cherry-picks, now in the core itself)

- Session rotation keys on the SQLite live session id (the transcript parse
  always fell back to `session-001`; one mixed T0 barrejant sessions).
- The bank review path no longer skips the FIRST due item (`pacingNote`'s
  model-path pre-pick is filtered out of `used` before `review-pick`).
- A session with nothing to persist exits 0 (the sweeper re-ran Capa B every
  minute forever and could roll a seeded SM-2 queue back over).
- `CORRECTION_RE` cap 120→400 + apostrophes (long Catalan corrections were
  silently dropped from the derived record — silent divergence with the
  Python fallback).
- `lib-paths.sh` resolves `FLOWED_HOME` AFTER loading `.env`.

### Fixed (taxonomy per domain, 2026-10-08)

- A language profile no longer files its work under math. Skills and error
  categories are the domain's own (`hooks/db_schema.py`, `server/src/taxonomy.ts`):
  `grammar` was stored as `computation` (Càlcul in the Stats), `vocabulary` as
  `facts`, and an unknown label as `calculation` (`calculation_I_went`). The
  record tool, the derived record, the Lesson's neglected-skill slot, the
  persistence hooks and the Stats panel follow the profile's domain.
- Language web shell: FlowEd brand/title/icon from the manifest, `Go` (not
  «Surprise me!»), no Vocabulary button (it lives inside Go), Reading above A1
  only, as in 0.5. The first-use «comptador desapareix» hint is gone.
- New: `scripts/flowed-check.py taxonomy`, `new-user.sh --domain language`,
  `flowed-profile.py --domain language`, `scripts/flowed-dev.sh` (test profiles
  on railab against the remote model).

### Changed (web + steps, 2026-10-08)

- **Marca:** l'app és «FlowEd» als dos dominis i el domini hi va al costat
  («FlowEd · Language» / «FlowEd · Math»): `brand` + `domain_label` al manifest.
- **Facts amagat a math** (`hidden_commands` del manifest; el codi es manté).
  Depèn del model i s'ha de provar molt abans de tornar-lo a mostrar.
- **Passos amb indicació:** cada pas d'un ítem `steps` té `goal` (què fer / quina
  propietat aplicar, sense donar el resultat) i el «Pas N de M» el mostra. Els dos
  problemes de `m7.problems_generic` es refan perquè cap pas ho resolgui tot.
  `mathbank.py validate` exigeix `goal`; `STEP_GOALS` el posa als generadors.
- **Feedback de mates correcte:** si la resposta és equivalent però en una altra forma (68/60 per 1 2/15) ho diu, i sempre afegeix «Com es fa» (el `why` de l'ítem). Els nombres mixtos s'expliquen amb `17/15 = 1 + 2/15` (`mixed_gloss`, també als 11 ítems existents). `hooks/bank.py` torna `given`.
- **End a language:** la web amagava l'ordre de `/math-…` però no la de `/fluent-…`, i el learner veia «Execute /fluent-end now: …». Ara tots dos prefixos són un xip (🏁 per End).
- **`reconcile` més precís:** compara l'última sessió (registres vs session-log) en lloc dels totals; un ítem de SM-2 sense entrada és ⚠ si és antic i ❌ només si és d'avui/ahir; les respostes qualificades només en prosa surten com a avís. `tests/test_bank_no_repeat.py`: pick+answer en bucle no repeteix cap ítem (nivell i extra).
- **Targeta Translate:** mostra sempre la frase a traduir (`x.good_luck_babe.002`
  deia només «Say it in English.»).
- **`flowed-check.py reconcile`:** registres ↔ progress/mastery/mistakes/session-log/SM-2. `tests/test_persistence_both_domains.py` passa el pipeline real (registres → persist-session → update-db → 6 BDs → reconcile + taxonomy) a language i a math, i el mateix **durant la sessió, sense End** (accumulate-session a cada resposta, idempotent, i Capa B no canvia cap total).
- **session-log:** `update-db.py` treu la sessió de plantilla (`{YYYY-MM-DD}`) que `new-user.sh` hi deixava; abans un perfil nou comptava 1 sessió de més.

### Changed

- The command logic is domain-neutral: the entry seam canonicalizes `fluent-*`
  → `math-*` for the engine while loading the raw domain file; the name regexos
  accept both prefixes.
- Suite: 728 Python tests + 14 server harnesses (was ~460/13 in the language
  product).

## [0.5.2] — 2026-08-26

### Fixed

- `fluent_deep_evaluate` can no longer fall into a tool-call loop. The
  27B kept calling the tool with placeholder content (observed:
  "PLACEHOLDER", "test", "x", "n/a", "ignore", "stop", "final") — each call
  cost a full deep-model inference (~18 s, up to 7 per turn ≈ 2 min).
  Two guards in `plugins/fluent.js` (both cheap, no deep round-trip):
  reject empty/placeholder answers, and cap at one real evaluation per
  turn.
- The web no longer renders the learner's message bubble twice. The SSE
  `message.updated` event arrives without parts, so the text-match dedup
  against the optimistic bubble failed and a second identical bubble was
  created (`web/app.js`).
- `scripts/flowed-web.sh` sanitizes the learner instance's environment
  (`-u OPENCODE_CLIENT -u XDG_STATE_HOME`, `FLUENT_DEV=0`): when the
  launcher was an opencode desktop shell, the web serve inherited
  `OPENCODE_CLIENT=desktop`, the plugin flipped into dev mode and the
  tutor prompt (AGENTS.md) was stripped from web sessions.

### Changed

- The `fluent_deep_evaluate` chip in the web now reads "avaluant resposta"
  (with a call counter) instead of the raw tool name.
- `/fluent-learn`, `/fluent-speaking` and `/fluent-writing` state
  explicitly: call the tool at most ONCE, only with the learner's real
  answer — never with placeholder or invented content.

## [0.5.1] — 2026-08-26

### Fixed

- Deep-model resolution no longer breaks when the global opencode config
  changes. New project-local provider `fluent-deep` (port 12321, model alias
  `deep`) in `opencode.json`; `tutor.md` and `learner.md` now use
  `model: fluent-deep/deep`. Previously the agents referenced
  `llama-local//<path>` from the global config, so renaming the provider
  (e.g. to `vllm-local`) made every 27B turn fail with
  `ProviderModelNotFoundError`.

### Changed

- `scripts/flowed-web.sh` now prints the status of both models at startup
  (`deep` on 12321, `face` on 12322 — OK / NOT RUNNING). Informational only:
  it never starts or stops them. Ports overridable via
  `FLUENT_DEEP_PORT` / `FLUENT_FACE_PORT`.
- Deep-model contract: whatever is served on `127.0.0.1:12321` is used as-is.
  llama.cpp needs no changes (it accepts any model name); vLLM must be
  launched with `--served-model-name deep`.

## [0.5.0] — 2026-08-22

### Added

- Fast "face" model for short structured turns: `omnicoder-9b` on the RTX 3090
  (port 12322, `scripts/llama-face.sh`) drives a new `tutor-fast` agent for
  `/fluent-vocab`, `/fluent-review`, `/fluent-progress` and `/fluent-setup`.
  First content in ~3-8 s instead of 20-40 s. Long sessions
  (learn/writing/speaking/reading) and free chat stay on the 27B model.
- Live `pensant… N s` counter in the web UI while waiting for the first token,
  plus a one-time hint. The SSE death fix from 0.4.x stays (proxy
  `server.timeout(req, 0)`).
- `read-db.py` compact mode (default, ~11KB instead of ~33KB) with due-review
  items including content/answer, top weak patterns and mastery; `--full`
  returns the complete databases for setup/debug.

### Changed

- Merged `AGENTS.md` + `LEARNING_SYSTEM.md` into one compact tutor guide
  (~6KB); removed `instructions: ["LEARNING_SYSTEM.md"]` from `opencode.json`.
  Per-turn context dropped from ~65k to ~14-20k tokens, cutting the 27B
  first-token time from ~36 s to ~9-15 s.
- `llama-face.sh`: default GPU is now 1 (CUDA index != nvidia-smi index on
  this machine; verified with a compiled CUDA probe).

### Fixed

- None outstanding — web SSE streaming, incremental render and command
  routing (command frontmatter `agent` wins over the request `agent`
  parameter) all verified end-to-end with headless Chrome CDP.

## [0.4.0] — 2026-08-21


### Added

- opencode support — run Fluent with any local LLM, no Claude Code required
  (the `.claude/` plugin is unchanged; both front-ends work side by side):
  - `.opencode/commands/fluent-*.md` — the 8 slash commands for the opencode
    TUI. Each preloads the learner databases via `read-db.py` so the model
    always has learner context in the prompt.
  - `.opencode/agent/tutor.md` — dedicated tutor agent; pin your local model
    in its frontmatter.
  - `.opencode/plugins/fluent.js` — opencode plugin replacing the Claude Code
    hooks: JSON validation + timestamped backups on data edits, session-start
    welcome, daily session-end snapshot, pre-compact safety backup. Reuses
    the existing `hooks/*.py` scripts via the Bun shell API.
  - `opencode.json` — project config: `LEARNING_SYSTEM.md` always loaded as
    instructions.
- README: "opencode + local LLM" section.
- `docs/opencode-migration/PLAN.md` — migration plan & phase tracking.

## [0.3.0] — 2026-06-15

### Added

- Milestones support in the `update-db.py` session payload. The new
  `milestones[]` field accepts either a bare string or an object
  `{ "milestone": <required non-empty string>, "date": <optional YYYY-MM-DD,
  defaults to the session date> }`. Each milestone is recorded in both
  `session-log.milestones[]` and `learner-profile.achievements[]`. Validation
  rejects malformed entries (exit `1`, no files written); an unparseable
  `date` falls back to the session date.

## [0.2.1] — 2026-06-11

### Fixed

- Hooks no longer fail on Windows with `No such file or directory` (#5).
  Plugin hook commands in `hooks.json` used the bash default-value syntax
  `${CLAUDE_PLUGIN_ROOT:-${CLAUDE_PROJECT_DIR:-.}}`, which Claude Code's own
  variable substitution does not understand on Windows — it replaced the
  variable names but left the `:-` separators literal, producing a single
  garbage path. Hook commands now use plain `${CLAUDE_PLUGIN_ROOT}` (always
  set for plugin hooks) and invoke scripts via an explicit `python3`/`bash`
  interpreter so they don't depend on shebang handling under Git Bash.

## [0.2.0] — 2026-05-14

### Breaking changes

All 12 skills renamed with a `fluent-` prefix to prevent collisions with other
plugins and Claude Code built-ins. Update any muscle memory or external
references.

| Old | New |
|-----|-----|
| `/setup` | `/fluent-setup` |
| `/learn` | `/fluent-learn` |
| `/review` | `/fluent-review` |
| `/vocab` | `/fluent-vocab` |
| `/writing` | `/fluent-writing` |
| `/speaking` | `/fluent-speaking` |
| `/reading` | `/fluent-reading` |
| `/progress` | `/fluent-progress` |
| `sm2-calculator` | `fluent-sm2-calculator` |
| `db-updater` | `fluent-db-updater` |
| `feedback-formatter` | `fluent-feedback-formatter` |
| `session-analyzer` | `fluent-session-analyzer` |

New session result files use `/results/fluent-{skill}-session-{NNN}.md`.
Existing files using the older `{skill}-session-{NNN}.md` naming are still
read by `fluent-session-analyzer` — no migration required.

### Fixed

- Plugin install no longer fails on first DB read. Skills now invoke helper
  scripts via `${CLAUDE_PLUGIN_ROOT:-${CLAUDE_PROJECT_DIR:-.}}/hooks/...`
  so the path resolves regardless of CWD.
- Added missing `hooks/ensure_data_dir.py` referenced by
  `fluent-setup`.

### Migration

```bash
claude plugin update fluent@m98
```

Then use the new slash commands. Your data (`~/.claude/fluent-data/` or
`./data/`) is unchanged.

## [0.1.0] — 2026-03-15

Initial release.
