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
