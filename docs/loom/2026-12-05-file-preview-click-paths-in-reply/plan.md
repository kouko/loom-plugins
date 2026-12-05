# Click file paths in replies and tool rows to open the file-preview pane — plan
intent: 2026-12-05-file-preview-click-paths-in-reply@079334da4
spec: docs/loom/2026-12-05-file-preview-click-paths-in-reply/spec.md@079334da4
charter: 1.1

## Task DAG
<!-- When a spec requirement changes after this commit, the un-landed
     tasks it touches are replaced and the reason is named in the commit
     message. Landed tasks stay as they are. -->
Wave 1 adds the pure link-rewriting function; wave 2 wires the reply redraw with pane text and width, then tool rows with the release (one file, so sequential).

**W1-01 Rewrite detected paths into pressable links in place**  after: none  acceptance: 1, 4, 6
- Files: `file-preview/hooks/refs.ts`, `file-preview/tests/refs.unit.ts`
- Test: A1 positive: four-forms-linked-label-unchanged; boundary: path-inside-link-not-double-linked. A4 positive: no-refs-text-identical; negative: code-fence-untouched. A6 positive: existing-path-linked; negative: missing-path-left-plain.
- Risk: exported `linkifyText(text, refs)` beside `findFileRefs` in `refs.unit.ts`-covered module; two callers (code-design §4); existing cases preserved (REQ-1, REQ-4; agent-decided).

**W2-01 Reply redraw with in-text links, English pane text, widest dock**  after: W1-01  acceptance: 1, 3, 4, 5, 6, 7
- Files: `file-preview/hooks/register.tsx`, `file-preview/tests/local/pane.test.tsx`
- Test: A1 positive: press-in-reply-opens-pane; negative: no-in-files-row. A3 positive: markdown-rendered; negative: code-numbered. A4 positive: no-paths-passthrough; boundary: summary-passthrough. A5 positive: content-label-english; negative: no-cjk-strings. A6 positive: deleted-says-gone; negative: missing-not-pressable. A7 positive: open-requests-max-columns; boundary: reopen-same-request.
- Risk: replaces engine reply drawing; existing `pane.test.tsx` row cases narrowed to press cases, rest preserved; herdr URL display is environment-bound (REQ-4; agent-decided).

**W2-02 Tool-row paths open the pane, release 0.2.0**  after: W2-01  acceptance: 2
- Files: `file-preview/hooks/register.tsx`, `file-preview/tests/local/pane.test.tsx`, `file-preview/.claude-plugin/plugin.json`, `file-preview/CHANGELOG.md`, `file-preview/README*.md`, `README.md`, `tests/test_file_preview_registration.py`
- Test: A2 positive: press-path-in-write-row-opens-pane; negative: bash-row-passthrough; boundary: running-row-passthrough.
- Risk: file tools only; header redrawn, result kept; minor bump 0.2.0 with pin test, READMEs state Claude Code 2.1.337 minimum (REQ-2; agent-decided).

**W3-01 Graduate the CJK-adjacent probe into the plugin suite**  after: W2-02  acceptance: 1
- Files: `file-preview/tests/probe-linkify-cjk-adjacent.unit.ts`, `docs/loom/2026-12-05-file-preview-click-paths-in-reply/evidence/probes/test_linkify_cjk_adjacent.test.ts`
- Test: A1 positive: `probe-linkify-cjk-adjacent.unit.ts` path-after-cjk-linked; boundary: detected-ref-linked-at-detection-boundaries in `refs.unit.ts`.
- Risk: probe caught a defect, so it moves unmodified (import path only) into the suite (closing-review probe graduation; agent-decided).

## Simplicity check
- Fold English text and widest dock (old W2-03) into W2-01, same files — taken
- One CJK-free test with an exact English label replaces the separate button test — taken
- Keep only the pane test for missing paths — declined: the unit case pins linkifyText's own contract cheaply

## Questions asked
① — what — 你要的是點回覆下方灰色連結列，還是直接點回覆內文裡的路徑？（answer: 對話裡面的檔案路徑可以點擊顯示預覽）
① — what — 工具執行紀錄那一列的路徑也要能點開 mod 預覽嗎？A 只做回覆內文／B 加入工具列（answer: B）
① — what — 預覽打開時要不要直接開到最寬（45%）？（answer: 要）
① — done — 修正目標確認並授權之後自動開 PR？（answer: 好）
② — behaviour — 點回覆句子／帶行號／工具列路徑 → 打開 mod 預覽（三個英文按鈕、Markdown 排版）；不存在路徑不能點；無路徑回覆不變；預覽開到最寬；英文訊息；herdr 下網址可能仍顯示，去不掉會回來問。對嗎？（answer: 對）
② — consequence — herdr 中連結可能顯示為「路徑 (網址)」；先試 FORCE_HYPERLINK，去不掉 ship 前回來決定（answer: 對）

## Risks
1. In herdr the host draws "label (url)"; Build checks whether `FORCE_HYPERLINK=1` hides it; if not, REQ-4 fails there and the user decides before ship.
2. Click routing and pane placement are proven only live or by `claude plugin test`; acceptance testing must run in the fullscreen renderer.
3. Redrawing replies may diverge from the engine's own reply look on future Claude Code versions; minimum version 2.1.337 stated.
4. The dev probe mod `link-click-probe` lives outside this repo (~/.claude/dev-mods); removed after acceptance, not a repo task.
5. skipped-by-instruction: finalize-review 2026-12-06 — user chose to ship the change unattested (PR shows verification absent) because the checker cannot accept the graduated node-run probe as an adversarial artifact; the adversarial step itself ran and its probe passed.
