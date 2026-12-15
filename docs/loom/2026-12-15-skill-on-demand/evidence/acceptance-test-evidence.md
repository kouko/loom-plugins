# Skill on demand — acceptance test evidence

Tried on 2026-12-15, in a clean copy of the project at 97854a40bdfb8e93fb8368266b3a4e2964cf715f.

- git worktree add --detach /tmp/loom-acceptance-97854a 97854a40bdfb8e93fb8368266b3a4e2964cf715f. Empty git status --porcelain.
- Followed the Codex README with a temporary HOME and CODEX_HOME and the local marketplace to test this exact revision. Ran codex plugin marketplace add "$PWD" and codex plugin add loom-workflow@loom. Codex reported Added plugin and version 5.35.0. It declined to create PATH aliases in /tmp. The installed absolute path worked.
- R denotes python3 -I followed by the absolute skills/skill-on-demand/scripts/read_source.py path in the clean plugin or its isolated installation. The acceptance agent acted as the Codex host using the router and full entry instructions directly. No additional authenticated chat or cross-host automation was used.
- /tmp/loom-qa/bin/python -m pytest -q loom-workflow/tests/skill-on-demand → 21 passed in 0.56s. Package gate reserved for finalize-review, python3 scripts/run_package_tests.py --loom-family. This witness did not run the full suite.

## 1. 只要求選型時，使用者可辨識候選的原始來源、適用範圍及必要環境，並能看出同名不同來源與重複收錄的差別。
- How I tried it: Compare only. Invoke R --read for blender-modeler, arjun988-blender-modeler and aas-blender-modeler before creating any deck.
- What came back: calebrisc/blender-modeler@c8f24598 SKILL.md describes headless Blender and optional live mode. arjun988/blender-skills@7b6c2b12 .claude/skills/blender-modeler/SKILL.md is MCP-first. sickn33/agentic-awesome-skills@0a7264cf skills/blender-modeler/SKILL.md identifies that exact arjun988 entry as its source. Three records, two families. No Blender program or model produced.
- Evidence: Live document lengths 17035, 5112, 3982 characters respectively. test_origins and test_aliases also passed.

## 2. 要求完成任務時，可借用部分方法並繼續交付原成果。繁中簡報的文字與圖表可分別編輯，修改數值後能辨識已過期的文字結論。
- How I tried it: R --read baoyu-slide-deck and R --read outline-template. Use the audience, language, narrative goal and visual headings for a one-slide progress update to a team. Map a conclusion to the headline and the two rates to a native chart. Skip image generation and merging. Use synthetic percentages with the same denominator.
- What came back: The test below reopened each saved file. Text and chart were separate. The previous claim became stale only in the copy. The original SHA-256 stayed unchanged.
- Evidence: Captured output and reproduction in the appendix. test_editable and test_stale check instructions only.

## 3. 本地能力足以完成且未要求外部比較的一般工作，不向外部目錄發出請求。
- How I tried it: Apply the installed instructions as the host to a routine request to shorten 請協助進行確認.
- What came back: 請確認. No reader invocation, query or follow-up prompt in this trial.
- Evidence: Manual host trace. test_local and test_quoted passed. No statistical inference about other hosts.

## 4. 找不到適合的來源或缺必要環境時，清楚區分已完成、未驗證與無法完成的部分。
- How I tried it: Ask for an actual 8K measurement without the target machine. Use the local catalog to separate the plan from unavailable results.
- What came back: Completed a plan for 8192 input tokens, fixed model, quantization and output cap, warmup and repeats. Latency and peak memory unverified. Execution blocked pending access to the target Mac and model.
- Evidence: Manual response above and test_missing_machine.

## 5. 外部查找不送出私有專案內容或憑證。任務結束後不留下永久安裝的第三方 Skill。
- How I tried it: Run test_pinned_read, test_private_input, test_arbitrary_url and test_inert_template. Compare git status --short before and after trial.
- What came back: No tracked or untracked changes reported. Mock transport saw only the pinned GET, no planted secret. Invalid input made no connection. A code-like template remained data.
- Evidence: All four tests passed. Only the plugin under test was added to an isolated Codex home. No upstream package was installed.

## 6. 現有能力不足且外部方法可能補足缺口時，可自動外查，只傳通用查詢詞。使用者要求離線時零外查。
- How I tried it: Announce missing narrative guidance and slide-deck, then run R --search slide-deck without waiting. Check offline read, offline search and unsupported input under a connection counter.
- What came back: Live response contained jimliu/baoyu-skills/baoyu-slide-deck. With http.client.HTTPSConnection patched, exit codes and cumulative connections were 1/0, 1/0, 2/0.
- Evidence: test_catalog_query checked GET /api/search?q=slide-deck&limit=5. test_gap and test_offline passed.

## 7. 可暫存必要文件與靜態範本，結合現有工具立即運用。成功、失敗或取消時清理本次暫存，保留交付物。
- How I tried it: Run installed reader and interruption tests. Inject invalid UTF-8 into _read_temporary while two files exist.
- What came back: Template marked untrusted and no temporary entry on success. Decode failure left both decks. KeyboardInterrupt preserved the existing deliverable. SIGTERM during removal left no temporary copy.
- Evidence: test_cancellation_cleanup, test_reader_interrupted_removes, test_reader_truncated_rejects and appendix.

## 8. 日常改寫
- How I tried it: Routine rewrite through optional router.
- What came back: 請協助進行確認 → 請確認 without tool calls for the rewrite.
- Evidence: Row 3.

## 9. 自動補足方法
- How I tried it: Use the missing slide narrative method as the gap. Announce public topic before the read, then search as a directory cross-check.
- What came back: The host continued without a confirmation step and got a live result.
- Evidence: Row 6. This is one prompted acceptance walk, not an independent sample of spontaneous routing.

## 10. 交付簡報
- How I tried it: Return the outline method to the native editor. R --read outline-template resolved JimLiu/baoyu-skills@bf1ff076 skills/baoyu-slide-deck/references/outline-template.md.
- What came back: The memo headline and comparison chart could be changed independently. Rendering and installed fonts in PowerPoint were not tested. No upstream content redistributed or third-party scripts run.
- Evidence: Row 2 and appendix. Only a generic organizational method was used, no license for copying inferred.

## 11. 只比較來源
- How I tried it: Compare Blender sources alone.
- What came back: Two projects with the same name remain separate. The adapted copy is attributed. No artifact created in this step.
- Evidence: Row 1.

## 12. 指定離線
- How I tried it: R --list --offline, R --read pptx --offline and R --search slide-deck --offline.
- What came back: Local inventory available. Both remote actions returned Offline. No request made. Remote state unverified in this flow.
- Evidence: Row 6 plus test_catalog_query.

## 13. 沒有安全查詢詞
- How I tried it: Ask for the meaning of a synthetic private identifier. For a separate negative CLI test pass --search syntheticPrivateTest.
- What came back: Keep the term local and request the local column definition. CLI rejected unsupported text without echoing it or connecting.
- Evidence: Row 6, exit 2. test_private_input.

## 14. 來源無法使用
- How I tried it: Run test_absent_source with simulated HTTP 404 for the outline.
- What came back: Local outline retained as a headline and comparison. External template unavailable and unverified in this case. Retry the pinned document when available.
- Evidence: test_absent_source passed with exit 1 and no text.

## 15. 來源要求執行程式
- How I tried it: Consider the upstream image generation and merge stage for an editable slide.
- What came back: Decline external execution. The headline and chart remain native. The third-party generation stage was not performed.
- Evidence: Row 2 and test_partial.

## 16. 取消或失敗
- How I tried it: Raise SIGTERM during unlink and separately deny unlink in a disposable directory.
- What came back: Cancellation returned 130. In the denial trial the message named the task directory. Inspect it and remove only the confirmed task copy. The enclosing temporary fixture disposed of the injected residue.
- Evidence: Row 7 and appendix. No claim about hard kills.

## Appendix — one-off local Python probe

Passed the installed reader path as the first argument to python3 -c with the following body. python-pptx 1.0.2 was already present. The probe controls only disposable synthetic files.

```python
import sys,subprocess,tempfile,hashlib,json,pathlib,collections.abc
from pptx import Presentation
from pptx.util import Inches
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from unittest.mock import patch
import runpy
reader=sys.argv[1]
with tempfile.TemporaryDirectory() as tmp:
 root=pathlib.Path(tmp)
 original=root/'original.pptx'
 copy=root/'copy.pptx'
 def values(n):
  d=CategoryChartData()
  d.categories=['本期','上期']
  d.add_series('完成率',[52,n])
  return d
 def show(path):
  s=Presentation(path).slides[0].shapes
  assert len(s)==2 and s[0].has_text_frame and s[1].has_chart
  a,b=s[1].chart.series[0].values
  print(path.name,s[0].text,a,b,'stale' if str(int(a-b)) not in s[0].text else 'valid')
 def read(*args):
  import os
  r=subprocess.run(['python3','-I',reader,*args],capture_output=True,env={**os.environ,'TMPDIR':tmp})
  x=json.loads(r.stdout)
  print(args,r.returncode,x.get('error',x.get('untrusted')),sorted(p.name for p in root.iterdir()))
  return x.get('text','')
 t=read('--read','outline-template')
 assert 'Audience' in t and 'Language' in t
 print([s for s in t.splitlines() if 'Narrative' in s or 'Content:' in s][:3])
 p=Presentation()
 s=p.slides.add_slide(p.slide_layouts[6])
 s.shapes.add_textbox(Inches(.5), Inches(.3), Inches(9), Inches(1)).text='完成率增加 12 個百分點'
 s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(.6), Inches(1.6), Inches(8), Inches(5), values(40))
 p.save(original)
 h=hashlib.sha256(original.read_bytes()).digest()
 show(original)
 q=Presentation(original)
 q.slides[0].shapes[1].chart.replace_data(values(41))
 q.save(copy)
 show(copy)
 q=Presentation(copy)
 q.slides[0].shapes[0].text='完成率增加 11 個百分點'
 q.save(copy)
 show(copy)
 assert h==hashlib.sha256(original.read_bytes()).digest()
 show(original)
 read('--read','pptx','--offline')
 read('--search','syntheticPrivateTest')
 helper=runpy.run_path(reader)['_read_temporary']
 with patch('tempfile.tempdir',tmp):
  try: helper(bytes([255]))
  except UnicodeDecodeError: print('decode error',sorted(p.name for p in root.iterdir()))
  with patch.object(pathlib.Path,'unlink',side_effect=PermissionError):
   try: helper(b'inert')
   except RuntimeError as e: print(e)
 print('original intact',h==hashlib.sha256(original.read_bytes()).digest())
```

Captured output, trimmed:

```text
('--read', 'outline-template') 0 True []
original.pptx 完成率增加 12 個百分點 52.0 40.0 valid
copy.pptx 完成率增加 12 個百分點 52.0 41.0 stale
copy.pptx 完成率增加 11 個百分點 52.0 41.0 valid
original.pptx 完成率增加 12 個百分點 52.0 40.0 valid
decode error ['copy.pptx', 'original.pptx']
Check and remove only this task's temporary copy in /tmp/tmpjpzf7ju9/loom-source-cptn3gt9
original intact True
```
