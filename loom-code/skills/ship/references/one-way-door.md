# One-way doors

A one-way door is a choice that is expensive or impossible to undo later.

## The five classes

Any one of these flags a consequence to disclose:

- **(a) Hard to swap later** — framework, language, database,
  authentication method, hosting platform, package manager.
- **(b) Creates money or a standing obligation** — paid services,
  third-party APIs that need an account, infrastructure someone must
  maintain.
- **(c) Limits what the user can do in future** — data formats, export
  ability, platform lock-in.
- **(d) Sets the ceiling on output quality** — recognition or generation
  model, algorithm, data source, when the candidates differ noticeably on
  an axis the user feels (accuracy, speed, cost per run, language or
  format coverage, privacy): any such axis differing by ≥ 20%, or the
  presence versus absence of money, privacy or coverage. Purely internal
  differences (memory, line count, maintainability) do not count. These
  thresholds flag consequences, not a reason to ask by themselves.
- **(e) An irreversible action on the user's existing state** — rewriting
  or deleting the user's data in place, changing an existing file format
  with no backup, sending the user's data off their machine. Rewriting,
  deleting, or sending the user's existing data off the machine requires
  explicit consent, even when there is no fork and only one way to do it.
  Independent acceptance testing happens in a clean environment, so it
  structurally never touches existing data.
