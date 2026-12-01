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
