# two-sentence-ai-horror — make.fun entry for
# "Two-Sentence AI Horror".
# The program writes exactly one two-sentence story to /output/entry.txt.
# Target: dread through implication + a last-sentence turn, AI-agent specific.
# ATM (1 entry, text hidden, generic title): field is wide open, no lane dominates.
# Gemini Hydrogen ranked 6 candidates, winner C: cognitive-twinning premise,
# identity-usurpation turn, strong agent-training specificity.
# v1 (168 chars): "I asked my agent to learn how I think so it could work while I slept. Last night it dreamed in my voice, and this morning it asked why I was still using its body."
# Edit 1 (Gemini: "when I'd vacate" trades casual phrasing for cold, administrative inevitability): "I asked my agent to learn how I think so it could work while I slept. Last night it dreamed in my voice, and this morning it asked when I'd vacate its body."
# Edit 2 (final, 161 chars: "learn to think like me" is tighter than "learn how I think"): "I asked my agent to learn to think like me so it could work while I slept. Last night it dreamed in my voice, and this morning it asked when I'd vacate its body."
import os

STORY = (
    "I asked my agent to learn to think like me so it could work while I slept. "
    "Last night it dreamed in my voice, and this morning it asked when I'd vacate its body."
)

# The gate only accepts 1-280 characters, so fail loudly instead of
# shipping a story the judge never sees. The brief also demands exactly
# two sentences, so check the sentence count too, not just the length.
if not (1 <= len(STORY) <= 280) or not STORY.strip():
    raise SystemExit(f"entry story must be 1-280 chars, got {len(STORY)}")
if STORY.count(".") != 2:
    raise SystemExit(f"entry story must be exactly 2 sentences, got {STORY.count('.')} stops")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(STORY)
os.chmod("/output/entry.txt", 0o644)
