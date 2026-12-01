import Testing
struct Second {
    @Test("Friendly name")
    func repeated() { #expect(3 > 0) }
}
