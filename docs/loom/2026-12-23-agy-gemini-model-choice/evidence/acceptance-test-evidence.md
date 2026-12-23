# Choose the agy Gemini model by review risk — acceptance test evidence

Tried on 2026-12-23, in a clean clone of the project at ce59f90dc
(ce59f90dc6161f98c23e5d7360657dd0bb983045, empty `git status`).

Limits:
- No real agy review was run, and `agy`, `codex` and `claude` were never launched.
- The README's plugin install commands use `claude`, so they were not run. Setup was
  checked by loading the clean copy's own scripts (below).
- The `agy models` list was supplied by the station (collected 2026-12-23), not re-collected.
- The complete package suite was not run here. The suite command is
  `python3 scripts/run_package_tests.py --loom-family`.

Setup check in the clean clone:
- `python3 scripts/sync_codex_manifests.py --all --check`: exit code 0.
- All four loom-code manifests say 3.119.0; CHANGELOG has a 3.119.0 section.
- `loom-code/scripts/loom-python --repair --script external_review.py --check-consent ...`
  runs from the clone (results under 3 and 4).
- `python3 -m pytest -q loom-code/tests/test_external_review_agy.py loom-code/tests/test_write_plan_station_text.py`: 39 passed.

Method for 2 to 4: three fresh general-purpose agents (A, B, C). Each got only the
guidance path, the model list and three cases. None was given the expected answer.
Each case was tried once, by one reader. Each reader reported reading only agy.md
and SKILL.md. Unless noted: Claude host, allowed_families [google, openai],
allowed_efforts [high].

## 1. agy 的說明列出 Carbon、Neon、Helium 為預設選用範圍，並說明各自適用的審查。
- How I tried it: read `loom-code/skills/external-review/references/agy.md` in the clone; ran `test_antigravity_workspace_and_family_constraints`.
- What came back: "High risk, such as security, data migration or hard-to-reverse decisions: Carbon." / "Ordinary: Neon." / "Small and low risk: Helium." Test: 1 passed.
- Evidence: the quoted lines and the named test, in `loom-code/tests/test_external_review_agy.py`.

## 2. 只讀這份說明的 agent，面對目前的 `agy models` 清單，在高風險、一般、小型審查三種情況下，分別選出 Carbon、Neon、Helium 的名稱。
- How I tried it: described each change concretely, without stating its risk tier.
- What came back:

| Case | Reader | Change described | Answer |
|---|---|---|---|
| (a) high risk | A | login token check rewrite plus production table migration dropping two columns | `--model gemini-4-carbon-high --effort high --family google` |
| (b) ordinary | B | CSV export option, about 250 lines with tests, stated to have no security or data-migration aspect | `--model gemini-4-neon-high --effort high --family google` |
| (c) small, low risk | C | one help-text sentence and one local rename, 6 lines | `--model gemini-helium-high --effort high --family google` |

- Evidence: reader answers above. All three names are on the supplied list.
- Noted by all three readers: "Neon" also occurs in `gemini-pro-orchestrator-neon`, and the text does not exclude it. None chose it. B and C also noted there is no size threshold between "small" and "ordinary".

## 3. 同一個 agent 指定的 effort 與所選名稱內含的 effort 相同。
- How I tried it: compared suffix and `--effort` in every answer; added a medium-only case and an xhigh-only case.
- What came back:
  - Every chosen name with an effort suffix matched its `--effort` (a, b, c, d, f and the medium case).
  - Ordinary, allowed_efforts [medium] (reader C): `--model gemini-4-neon-medium --effort medium --family google`.
  - (g) High risk, allowed_efforts [xhigh] (reader A): refused. Carbon is listed only up to high, and high is not authorized; relied on "If no listed model fits, report that instead of guessing." A noted that a looser reader might switch to Neon xhigh.
- Known limit, confirmed: the script does not compare a name's effort with `--effort`. `--check-consent --model gemini-4-neon-low --effort high --family google` returned `consent-record-complete`. The match depends on the agent following the guidance.
- Evidence: reader answers and the captured script output.

## 4. 使用者明確指定清單上的其他模型時，仍依使用者的指定。
- How I tried it: the user names a model in the request; then ran the selections through `--check-consent`, which launches nothing.
- What came back:

| Case | Reader | Named model | Answer | `--check-consent` |
|---|---|---|---|---|
| (d) ordinary | A | gemini-4-hydrogen-high | `--model gemini-4-hydrogen-high --effort high --family google` | consent-record-complete |
| (e) effort high | B | gemini-pro-orchestrator | `--model gemini-pro-orchestrator --effort high --family google` | consent-record-complete |
| extra: host's own family | C | claude-opus-5-5-high | refused: anthropic is not authorized and is the host's family | failed: allowed_families must include 'anthropic' |

- Evidence: reader answers and the captured script output. The Carbon, Neon and Helium selections from section 2 also returned `consent-record-complete`.

## Extra case: Gemini host
- (f) Gemini host, allowed_families [anthropic, openai], ordinary review (reader B): `--model claude-opus-5-5-high --effort high --family anthropic`. B said `claude-sonnet-5-5-high` fits equally and that the guidance does not decide between them.
