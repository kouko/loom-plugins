For an existing completed Xcode result, declare
`{"command":"native-xcresult","artifact":"<committed Swift source>",
"native_result":{"bundle":"<xcresult path>","target":"<target>","test_id":"<nodeIdentifier>"}}`
and copy the reviewer's `native_run` into its confirmation. This internal
declaration reads results and launches no tests. Supply reviewers the bundle,
selection and committed build/run provenance artifact; follow the native
confirmation contract in `../../../agents/reviewer.md` for the shared acquisition
entry, pinned schema 0.4.0, canonical snapshot digest and complete binding fields.
Do not replace independent provenance inspection with a fresh HEAD assertion.
Native quotes remain nonblank but are not text-line matched; native identity
does not require source_to_test or global name uniqueness. Known negative,
incomplete or unsupported native results cannot fall back to text confirmation.
Standalone text confirmation remains unchanged. GUI and CLI result ingestion
share the reader; this does not claim successful CLI test initiation.
