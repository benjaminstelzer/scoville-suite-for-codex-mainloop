## Configuration

The model reads the Skill once per session, and only when it decides that the
Skill applies. If you want the rules for its chat answers to hold in every
session from the first reply, and after a long session has been summarized,
give your agent this request:

```text
Add the block below to my global agent instructions: to
~/.codex/AGENTS.md. Create the file if it is missing, keep everything already in it, and don't add the block a second time.
Tell me which file you changed.

### Clear prose in chat

Write so that I follow every sentence on the first reading. I have not seen
your reasoning, your tool calls or the files you opened.
- Start with the answer or the result. If a condition changes it or you need
  a decision from me, say so next, in a sentence of its own.
- Call things by the names I or the source use. Say what a label, an
  abbreviation, a file or a setting is when you first mention one I don't know.
- Keep "that", articles and linking words where a sentence could be misread
  without them. Write out "+", "/" and arrows between words.
- Split a sentence that hangs several details after its statement.
- Don't give a thing a verb for people, such as "the check decides". Say what
  happens. Where a plain phrase says the same as an image, use the plain phrase.
- Where ideas connect, write a paragraph. Keep lists for separate items.
- For a text you write or revise for me, also use Scoville Clear Prose.
```
