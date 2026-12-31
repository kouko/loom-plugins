# Knowledge triage — design-system

## When to stop

Stop before committing a color, type, component or output convention whose
meaning neither `PRINCIPLES.md` nor the user's own words settle. Examples:
which color means a market rise, how a negative value is shown, or whether a
quarter is fiscal or calendar.

A choice that carries no such meaning, such as an exact hex or spacing value,
is yours to make.

## Ask who can overrule the answer

- **`project-local`** — only this project's documents and people. Read the
  project's documents, or ask the user.
- **`domain-convention`** — an outside authority, such as an industry standard
  or a regulator.
- **`craft`** — design or engineering literature.

Send `domain-convention` and `craft` questions to `loom-design:design-research`,
then apply its finding. This skill never searches the web and never guesses the
answer.

## If it is still undecided

Leave the convention out of the tokens. Write the question in `DESIGN.md`, under
a `## Open questions` section placed after the canonical sections, and tell the
user about it when you read the file back in step 3. The structure validator
accepts the extra section.
