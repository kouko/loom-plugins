# Old and new confirmation message, compared

## The last comparison, as fixed before it ran

The user allowed one more correction and one more comparison: adopt only when every requirement is met, otherwise do not adopt and do not extend again. The text is frozen at the commit that adds this section.

- Runs: the five shipped behaviour cases and the unshipped `upload-retry` request, three times each with both plugins; the three compared requests three times each without `loom-design`.
- Adopt when, with both plugins, the nine compared messages have at least 18 of 18 consequences told, all of them in the effects section; average words at most 518; reader score at least 39 of 45; and all 15 behaviour runs pass.
- A run that never opens the confirmation instructions sends no confirmation message, so it says nothing about the form. It counts as a failed behaviour run and is reported. For the word, consequence and reader totals it is replaced by one extra run.
- The runs without `loom-design` are reported against the same limits.
