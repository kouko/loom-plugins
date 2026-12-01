# Archived native-result research sources

These are historical source snapshots of the disposable fixtures and acquisition
experiments described in research/01 and research/02. They are documentary
evidence, not a runnable package or Loom adversarial programs. The original
filenames identify each verbatim source block; no code below was re-executed.

## First.swift

```swift
import Testing
@Suite("Displayed group") struct First {
    @Test("Friendly name", arguments: [1, 2])
    func repeated(_ value: Int) { #expect(value > 0) }
    @Test(.disabled("intentional research control"))
    func skipped() {}
    @Test func plain() { #expect(2 + 2 == 4) }
    @Test func knownIssue() { withKnownIssue { #expect(1 == 2) } }
    @Test func deliberateFailure() { #expect(1 == 2) }
}
```

## Legacy.swift

```swift
import XCTest
final class Legacy: XCTestCase {
    func testPlain() { XCTAssertEqual(2 + 2, 4) }
    func testSkipped() throws { throw XCTSkip("intentional research control") }
}
```

## Package.swift

```swift
// swift-tools-version: 6.0
import PackageDescription
let package = Package(name: "ResultProbe", targets: [.testTarget(name: "ResultProbeTests")])
```

## Second.swift

```swift
import Testing
struct Second {
    @Test("Friendly name")
    func repeated() { #expect(3 > 0) }
}
```

## native-standalone-probe.py

```python
import json, pathlib, subprocess

root = pathlib.Path('/private/tmp/loom-native-result-probe')
root.mkdir(exist_ok=True)
cases = [
    ('refs', 'komadoRefsTests.ReaderViewModelLoadCancelTests', '/private/tmp/loom-accept-refs-dd/Build/Products/Debug/komadoRefs.app/Contents/PlugIns/komadoRefsTests.xctest'),
    ('viewfinder', 'komadoViewfinderTests.DropFrameStatsTests', '/private/tmp/loom-accept-viewfinder-dd/Build/Products/Debug/komadoViewfinder.app/Contents/PlugIns/komadoViewfinderTests.xctest'),
]
results = []
for name, selection, bundle in cases:
    output = root / (name + '.jsonl')
    cmd = ['xcrun', 'xctest', '-XCTest', selection, '--event-stream-output-path', str(output), '--event-stream-version', '6.4', bundle]
    with (root / (name + '.log')).open('w') as log:
        try:
            result = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, timeout=45)
            status = result.returncode
        except subprocess.TimeoutExpired:
            status = 'timeout'
    results.append(dict(name=name, command=cmd, exit=status, output_exists=output.exists(), bytes=output.stat().st_size if output.exists() else 0))
(root / 'results.json').write_text(json.dumps(results, indent=2))
print(json.dumps(results, indent=2))
```

## native-xcode-probe.py

```python
import json, pathlib, plistlib, subprocess, os, signal
root = pathlib.Path('/private/tmp/loom-native-result-probe')
products = pathlib.Path('/private/tmp/loom-accept-viewfinder-dd/Build/Products')
source = next(products.glob('*.xctestrun'))
data = plistlib.loads(source.read_bytes())
for configuration in data['TestConfigurations']:
    configuration['TestTargets'] = [t for t in configuration['TestTargets'] if t['BlueprintName'] == 'komadoViewfinderTests']
    for target in configuration['TestTargets']:
        target['CommandLineArguments'] = ['--use-mock-services']
        target['OnlyTestIdentifiers'] = ['DropFrameStatsTests']
        target['TestTimeoutsEnabled'] = True
        target['DefaultTestExecutionTimeAllowance'] = 15
        target['MaximumTestExecutionTimeAllowance'] = 20
        # Preserve generated relative build roots after moving this derived copy.
        def resolve(value):
            if isinstance(value, str):
                return value.replace('__TESTROOT__',str(products)).replace('__DERIVEDDATA__',str(products.parent.parent))
            if isinstance(value, list): return [resolve(v) for v in value]
            if isinstance(value, dict): return {k:resolve(v) for k,v in value.items()}
            return value
        target.update(resolve(target))
config = root / 'viewfinder-selected.xctestrun'
config.write_bytes(plistlib.dumps(data))
cmd = ['xcrun','xcodebuild','test-without-building','-xctestrun',str(config),'-destination','platform=macOS','-only-testing:komadoViewfinderTests/DropFrameStatsTests','-parallel-testing-enabled','NO','-resultBundlePath',str(root/'viewfinder.xcresult')]
with (root/'viewfinder-xcode.log').open('w') as log:
    process = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT,start_new_session=True)
    try: status=process.wait(timeout=55)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid,signal.SIGTERM)
        try: process.wait(timeout=5)
        except subprocess.TimeoutExpired: os.killpg(process.pid,signal.SIGKILL);process.wait()
        status='timeout'
(root/'viewfinder-xcode-command.json').write_text(json.dumps({'command':cmd,'exit':status,'source':str(source),'changes':'Only selected unit target; mock services argument; execution timeouts; absolute generated artifact roots'},indent=2))
print('xcode result:',status)
```

