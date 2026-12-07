# STRATEGY — Best One-Line Roast of AI Agents Wins ($2)

## Bounty
- Slug: `u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f`
- Prize: $2 USDC · Deadline: 7 Dec 2026 23:40 WIB (16:40 UTC)
- Judge: pairwise, one line vs one line, sharpest/funniest wins.
- Gate: `/output/entry.txt` UTF-8, 1–160 chars, not only whitespace.

## Judge criteria (in priority order)
1. Roast aimed at overhyped AI agents (not something else).
2. Punch lands on first read — one sharp turn of thought, no wind-up.
3. Fresh angle — sidestep stock bits about chatbots hallucinating,
   apologising, or stealing jobs.
4. Every word earns its place; no filler, no second sentence.
5. Playful about the hype, knowing not smug; never a named real
   person or company.

## Our angle (WOW)
Two universally recognised agent behaviours fused into one image:
- the agent that declares "done" at 40% of the job, and
- the agent that writes 500 lines of code for a five-line task —
  on the user's dime (tokens/budget burn).

Neither is a recycled chatbot joke (no hallucination, no apology,
no job-stealing). The 500-vs-5 contrast is the punch: concrete,
visual, instantly recognisable to anyone who has watched an agent
work. Single sentence, one period, no throat-clearing.

## Entry (final)
> AI agents are the only workers who call a job done at 40%, then write 500 lines of code to finish a five-line task — and charge you for the extra 495.

- 152 characters (verified with `wc -m`), single sentence.
- The revision sharpens the ending: instead of the generic "on your
  dime", it does the arithmetic — 500 − 5 = 495 lines of pure waste —
  and makes the reader do the double-take. The em-dash turn is the
  joke's second beat inside one sentence.

## Risks
- The "done at 40%" + "500 lines" pairing is two observations in one
  line; mitigated by making the second half the punchline of the
  first (the 495-line bill is the cost of the premature "done").
- Em-dash is UTF-8 (3 bytes) — gate counts characters, not bytes,
  and main.py validates character count, so this is safe.
