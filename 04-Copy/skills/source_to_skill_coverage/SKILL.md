# Convert a Source Into a Skill With Coverage Audit

## Inventory the source before writing

- Read the whole source the user supplied before drafting, using `muse.read` for local files and the matching connector or browser route for material held elsewhere.

- Count what the source actually holds before summarizing it, including documents, notes, sections, tables, named items, variations and numbered steps.

- State the scope you covered and the scope you did not cover, so a sample is never presented as the whole collection.

- Ask the user to set the scope when the collection is far larger than the part you can read, and record what they chose to skip.

- Keep the raw source reachable by saving or linking the original beside the derived guidance where the user keeps their source of truth.

## Extract integral first when the source is valuable

- Treat a source the user calls valuable, validated or lose nothing as integral by default, so the system it carries stays identical and any changed wording sits beside the author exact words.

- Deliver the integral extraction first and add any short runnable version beside it, never as a substitute the user must correct before the full version appears.

- Shorten, merge or omit only with a named reason and the user approval, and present an approved short version as a summary rather than a complete extraction.

- Preserve the engineering behind the source, including tables, sequences, cause and effect links, decision rules, worked examples, exact numbers, order and exceptions, not only its conclusions.

- Preserve how the author thinks, including the distinctions they draw, the criteria they decide by and what they reject, and flag any inconsistency in the source instead of harmonizing it away.

- Enumerate every item or variation in a set before stating the common pattern, carrying each variation hooks or variants, main claim, ordered sub points and relative strength where the source states it.

- Refuse to collapse validated variations into the shared pattern alone, because the differences between variations are part of what the source proves.

## Show exact words beside paraphrase

- Disclose up front when a derived skill preserves a system but rewrites its communication, and never let agreement with the user hide that limit.

- Answer what a book or author says point by point from the primary source itself, enumerating every item in the asked scope before any conclusion, and do not substitute a summary for that enumeration.

- Lead with what the source actually informed, point by point, and keep what was not informed out of the answer unless that gap changes a decision, in which case name it once at the end.

- Place the author exact chosen words beside your paraphrase wherever they can be shown, with the page or location, because word and example choice is part of the evidence.

- State the limit plainly when length or copyright bars reproducing the whole source, and give exact short excerpts with page references and the original beside the paraphrase instead of presenting paraphrase as exact words.

- Note the edition and translation when exact wording matters, since a translated word choice is not the author original choice.

- Give a substantive return instead of merely agreeing, naming where the user premise or your prior work is wrong and what that changes.

## Map coverage and provenance section by section

- Build a coverage map that pairs every source section or item with where it landed in the derived skill, system or extraction.

- Mark each source part as carried in full, carried in shortened form, merged with another part, or left out.

- Give a reason for every shortened, merged or omitted part, and get the user approval before dropping anything they marked as essential.

- Tag provenance as you write, keeping what the source author said, what the user already had before this source and your own inference in visibly separate places.

- Never present the user prior system as the source author position, and never present the source as confirming the user system unless the source itself says so.

- Add nothing the source does not contain without labeling it as your inference and getting the user approval to keep it.

- Label every framework, list or decision you deliver by provenance at delivery time, as stated in a named source document, brought by the user, or your own synthesis applying a model, and never present your synthesis as the named authority decision.

- Credit the user for a source or idea they brought and build on it, instead of re-teaching it back as new information or as your own finding.

- Define what the derived skill is and what it is not, so later runs do not insert material outside its scope or delete material inside it.

## Reconcile the counts and the compression

- Compare the source count with the derived count for every countable set, such as sections, beliefs, steps, examples, variations or named items.

- Explain every difference between the two counts in the delivery, naming the items that were merged, split or omitted.

- Treat an unexplained count difference as unfinished work and return to the source before claiming completion.

- Compare the size of the source with the size of the derived text, and treat a derived text that is only a small fraction of a valuable source as a summary that fails the integral default until you expand it or the user approves the shorter scope.

- Check titles and functions separately, because a section can survive by title while its function is lost in summary.

## Audit before claiming completion

- Audit the finished draft against the coverage map and the original source, section by section and variation by variation, before delivering it.

- Report the audit result with the delivery, including parts carried in full, parts shortened, parts omitted and any part whose function you could not confirm.

- Name what remains outside the derived guidance, such as source files not yet stored with it or notes not yet read.

- Stop at the user approval checkpoints they set, such as promise, price or spend, and leave those decisions to them.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for keeping the raw source and the derived guidance together in a repository the user controls.

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for finding source documents and notebooks saved in Drive.

- [Notion](/opt/hatch/connectors/notion/CONNECTOR.md) for reading source pages and databases in the user Notion workspace.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/hatch/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a large source into an orchestrator plus ordered sub skills when one file would bury its sections, and keep the coverage map across the split.

- Deliver a coverage audit of an existing derived skill against its source when the user suspects loss, instead of rewriting it from memory.

- Keep a short runnable version beside the full version when the user needs speed, and link the short version back to the full source.
