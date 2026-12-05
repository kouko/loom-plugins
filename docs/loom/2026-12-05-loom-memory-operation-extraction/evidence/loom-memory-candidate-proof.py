import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('contract', '/private/tmp/loom-memory-operation-extraction/loom-workflow/tests/loom-memory/test_skill_contract.py')
contract = importlib.util.module_from_spec(spec)
spec.loader.exec_module(contract)
root = Path(sys.argv[1])
text = contract._read(root / 'SKILL.md')
for operation in contract.OPERATIONS_NAMES:
    route = f'references/{operation.lower()}.md'
    assert route in text, f'missing direct operation route: {route}'
    body = contract._read(root / route)
    assert contract._section(body, operation).strip()
assert 'Read the selected procedure in full before acting' in text
