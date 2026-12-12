"""Recompute the bounded original-text extraction, not model equivalence."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
SKILL = ROOT / "loom-code/skills/closing-review"
baseline = json.loads((HERE / "baseline.json").read_text())
original = baseline["package"]["SKILL.md"]
entry = (SKILL / "SKILL.md").read_text()
marker = "<!-- gate: review.external-dispatch -->"
end_marker = "<!-- /gate -->"


def gate(text):
    start = text.index(marker)
    end = text.index(end_marker, start) + len(end_marker)
    return text[start:end]


external = (SKILL / "references/external-dispatch.md").read_text().rstrip("\n")
restored_external = external.replace("(../../external-review/SKILL.md)", "(../external-review/SKILL.md)")
restored_external = restored_external.replace("`lenses.md`", "`references/lenses.md`")
restored_external = restored_external.replace("`../../../agents/reviewer.md`", "`agents/reviewer.md`")
assert restored_external == gate(original).split("\n", 1)[1].rsplit("\n", 1)[0]

native = (SKILL / "references/native-confirmations.md").read_text().rstrip("\n")
restored_native = native.replace("`../../../agents/reviewer.md`", "`../../agents/reviewer.md`")
start = original.index("For an existing completed Xcode result, declare")
end = original.index("\nFor a selected outside reviewer, copy", start)
assert restored_native == original[start:end].rstrip("\n")

early_route = "If the handoff includes an existing completed Xcode result, read\n[the native-confirmation procedure](references/native-confirmations.md) in full\nbefore assembling reviewer inputs.\n\n"
late_route = "When the handoff includes an existing completed Xcode result, read\n[the complete native-confirmation procedure](references/native-confirmations.md)\nin full before assembling reviewer packets or finalization inputs. Known\nnegative, incomplete or unsupported native results cannot fall back to text\nconfirmation. Without a native result, do not load that procedure."
assert entry.count(early_route) == entry.count(late_route) == 1
restored = entry.replace(gate(entry), gate(original)).replace(early_route, "").replace(late_route, restored_native)
assert restored == original
assert re.findall(r"<!-- gate: ([^ ]+) -->", entry) == baseline["gate_ids"]

for relative, text in baseline["package"].items():
    if relative != "SKILL.md":
        assert (SKILL / relative).read_text() == text

for name in ("external-dispatch.md", "native-confirmations.md"):
    path = SKILL / "references" / name
    assert f"(references/{name})" in entry
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        assert (path.parent / target).is_file(), target
assert (SKILL / "references/../../../agents/reviewer.md").is_file()

result = {
    "original_revision": baseline["revision"],
    "external_body_preserved_after_path_rebase": True,
    "native_body_preserved_after_path_rebase": True,
    "whole_entry_reconstructed_byte_for_byte": True,
    "other_original_package_files_unchanged": True,
    "gate_identities_unchanged": baseline["gate_ids"],
    "direct_reference_links_resolve": True,
    "entry_words": [baseline["entry_words"], len(entry.split())],
    "package_words": [baseline["package_words"], sum(len(p.read_text().split()) for p in SKILL.rglob("*") if p.is_file())],
    "population": "UTF-8 files; whitespace-separated words, not tokens or runtime context",
}
(HERE / "static-checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
