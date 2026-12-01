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
