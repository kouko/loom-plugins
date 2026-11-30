# Logic prototype

Use this when exploring business rules, state transitions or model behavior rather than appearance.

- Write the question and the current-versus-proposed semantics at the top of a portable, self-contained HTML page by default. Use ordinary HTML/CSS/JS, no server or dependencies when sufficient.
- Represent the actual decision logic separately from presentation and event handlers (a reducer, state machine or pure functions, as appropriate). Keep the boundaries of any simplified data model visible. No live persistence.
- Show all relevant state in domain terms after every action, not only raw JSON. Make illegal actions and their effects explicit when they matter.
- Provide free-play action controls and resettable guided scenarios for consequential sequences or edge cases. Each guided step performs the real demo action; start from a known initial state. Compare competing policies on the same inputs where useful.
- Exercise the initial state, representative actions and reset, including the sequence that distinguishes alternatives. Report what was actually checked; do not claim equivalence to production from simulated behavior.
