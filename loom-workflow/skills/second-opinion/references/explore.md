# Blind comparison

No incumbent yet is valid in `explore` and **distinct from an incomplete packet**: record it as **not yet existing**, then
run a single blind proposal or state that this consultation shape does not apply.
An incumbent that exists but was not supplied is instead a missing packet section.

If only one candidate is eligible, surface the degraded choices at the
checkpoint. One candidate cannot serve as both proposer and judge.

Both opposite-order judge runs use identical accepted executor, model and
effort settings. Each run uses a fresh process and is verified separately.

## Three roles and blind judging

In `explore`, use three distinct roles:

- `proposer`: sees the problem, constraints, and rejected options with reasons,
  but never the incumbent;
- `normalizer`: compresses both answers into matching cards without changing either claim; and
- `blind judge`: compares the anonymized cards without origin labels.

Assemble the proposer packet without the `incumbent proposal` section.

The proposer **never sees the incumbent solution** in its packet—not quoted,
summarized, or paraphrased. Any leak means **that leg is void**. Retry an empty
output with the same blind packet, incumbent-free and with **no prior challenger output**.

## The shared card template

The `normalizer` compresses the incumbent and the challenger into one template,
each field in the same order in both cards:

- `core claim` — what the proposal asserts should be done.
- `key assumptions` — what must hold for the claim to work.
- `failure modes` — how it breaks.
- `cost` — what it takes to do it.

Reject a card missing any field as `missing-field`.

### Normalisation compresses; it never rewrites

The normaliser shortens wording and drops repetition. It
**must not rewrite the substance** of either proposal: a card whose `core claim` says something the
source proposal did not say is rejected and the card is redrafted from the
source. Every claim in the source appears in the card, compressed.

When the two drafts differ greatly in length, compress the longer one further
until the two cards are of **comparable length before anonymisation** — a
length difference is itself a tell that identifies the incumbent — and drop no
claim while doing it.

After normalisation, if both cards make substantially the same claim, **degrade to a single leg**, skip blind judging, and disclose that result. This is available **never before normalisation**.

### When the normaliser authored the incumbent

The normaliser must not be the executor that authored the incumbent proposal.
When no other executor is available and that pairing is used anyway, set
`normalized_by_is_incumbent_author` to true and carry that field into the report
as-is, unsoftened.

### Both bias controls are mandatory

- **Anonymisation** treats identity bias: remove direct origin labels and
  indirect tells such as register, length, and first person.
- **Order counterbalancing** treats position bias: judge the same pair in **two runs in opposite presentation orders**, each in a **fresh executor process** with no shared transcript, session, or
  cache, and record that isolation.

These are **two separate controls** and **either one alone is insufficient**.
Neither substitutes for the other or for the second run: **a prompt reminder is not a substitute for a second run**. **Reusing one session for both orders** invalidates the pair. Reject a pair **anonymised but judged in a single order**; one **judged in both orders with the origins visible**; one where **only the forward run carries a verdict**; or a judge learning the incumbent, which **voids every verdict from that leg**. De-anonymize **only after every scheduled swap run has a verdict**. Opposite verdicts are **recorded as inconclusive rather than averaged**.

Blindness concerns the **packet**, not everything the proposer could read. Before
claiming it, ask whether `scope_boundary` could contain the incumbent. If yes or
unknown, make no **unconditional blindness claim**; qualify it in place: the packet omitted the incumbent, but the
reachable files may describe it, so the answer is not guaranteed blind. Claim
full blindness only when that boundary cannot reach incumbent material and state
the basis. Wherever this applies, **state the qualification** where blindness is claimed.
