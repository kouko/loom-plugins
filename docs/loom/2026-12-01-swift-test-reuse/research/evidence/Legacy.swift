import XCTest
final class Legacy: XCTestCase {
    func testPlain() { XCTAssertEqual(2 + 2, 4) }
    func testSkipped() throws { throw XCTSkip("intentional research control") }
}
