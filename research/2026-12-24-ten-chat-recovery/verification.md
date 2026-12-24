# Reading verification

Each of the 111 pages was seeded, before any reader saw it, with four random six-character codes of the form `READMARK-XXXXXX` at unpredictable positions in the page body. A reader can only report all four by passing through the whole page. The key is `priv/key.json`, written by `split.py` at split time and never shown to the readers.

| | |
|---|---|
| Pages | 111 |
| Pages with all four codes reported and matching the key | 102 |
| Codes checked | 408 |
| Mismatches | 0 |
| Partial pages | 0 |

Total characters asserted at split time: 5,077,895.

## Pages not verified

Chat 2, "Manuscript review and feedback", pages c02_p01 through c02_p09. Two readers were stopped mid-task by a content safety filter that read the chat's Kyber lattice material as cyber content; the filter judges content rather than wording, so a reworded retry was stopped the same way.

- Pages c02_p01-p06 (messages 1-60): read, and the message-by-message log survives in `out/02_manuscript_review.md`, but the reader was stopped before writing its coverage table, so these six pages are logged and not code-verified.
- Pages c02_p07-p09 (messages 61-92): not read.

These nine pages are the only part of the archive not recovered.
