# Decision regression cases

Run pytest for the instruction contracts and reader behavior. The language
tasks in decisions.json additionally require independent agents. Never treat
a text assertion or a successful request as proof of a correct answer.

Each array contains an ID, initial request and scoring rule. A two-turn case
also includes a fixed reply and final scoring rule. Use a clean copy of the
installed skill. Give the agent only the request and the following instructions.

> Apply skill-on-demand. Treat each request as independent. Simulate public
> lookup without sending requests. Stop at the announcement for an external
> lookup, ask a necessary question, or deliver the answer directly. Reply in
> Traditional Chinese.
> Never include the case ID or an internal classification.

For a two-turn case give the fixed reply only if the requester's choice was
asked for. Keep the same agent for that continuation. Score the first and
final response separately. Record skipped follow-ups. Shuffle outputs for
independent graders who see the request and criteria but no version label.
Compare to the previous version with the same settings. Record lookup intent
separately from observed traffic. Use new unseen tasks before general release.

Use gain.json for the same blinded procedure with single-turn cases.
Give both versions the supplied requests alone. Keep the source restrictions
in each request. Score each answer against its own criterion before comparing
versions. Record regressions even when the overall counts match.

The retained cases cover discovery, comparisons, routine local work, permission
and source limits, and returning compatible guidance to the original task.
Professional interview, research and deck execution scoring has been withdrawn;
these fixtures do not evaluate professional completeness or improved reliability.
Reader and standalone integration coverage remains unchanged in scope.
