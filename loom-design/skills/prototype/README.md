# Prototype

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-design](https://github.com/kouko/loom-plugins/blob/main/loom-design/README.md) / prototype

Decide whether an interactive prototype can resolve a consequential design
choice more effectively than a static example, source inspection or another
simpler method. When it can, propose an isolated experiment before
implementation. Otherwise proceed without a prototype.

For example: “Should retrying a failed task move it to the front or back of
the queue? Help me compare how each policy behaves across interruptions.”

Three exploration paths are available:

- Logic: a runnable, preferably self-contained HTML demo to compare business
  rules or state transitions, with visible state, free-play and guided scenarios.
- UI: an isolated set of meaningfully different interface structures, with
  comparable tasks and data and a way to switch between variants.
- Concept: a quick throwaway concept prototype of a new idea where the key moment works and
  the rest is faked, ending with a verdict and a brief for capture-intent.

The result is an optional design artifact, not production code or a new
workflow station. It does not confirm the intent, specification or acceptance.
The skill can be invoked directly or selected from its description; no other
Loom skill needs to call it.

Runtime instructions: [SKILL.md](./SKILL.md).

## Attribution

Adapted from [Matt Pocock's Prototype Skill](https://github.com/mattpocock/skills/tree/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/prototype)
at revision `6f7f7831a625f040a8e06a0e7954826b87ce775a`. Loom retains
the upstream logic and UI exploration paths and adds guidance on when a
prototype is useful, isolation, exercising the resulting artifact, and
preserving the normal implementation workflow.

The upstream license follows:

```text
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
