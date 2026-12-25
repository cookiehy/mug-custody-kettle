# Strategy

## Approach

The brief wants one witty text, under 159 characters, that an empty desk mug would send its owner at 3 PM begging for a refill. The mug should sound wronged, not just thirsty, so the line gives it evidence: the plant got watered twice, the keyboard drank its coffee, and only the mug got nothing.

## Why this ending

A refill plea needs a threat the mug could actually make. Filing for custody of the kettle turns the mug into a neglected partner in a domestic dispute, which is funnier and more specific than unionizing with the spoon or holding pens hostage, and it keeps the coffee world intact.

## Final line

3 PM, still empty. The plant's been watered twice and your keyboard drank my coffee — refill me before I file for custody of the kettle.

Character count: 136 (one line, within the 159 limit).

## Revision record

- Draft 1 (155 characters): "3 PM. I'm empty, your keyboard is wearing this morning's coffee, and the plant got watered twice — refill me before I start photosynthesizing out of spite."
- Ran `MAKEFUN_OUTPUT_DIR=/tmp/mug-refill-v1-out python3 main.py` and counted 155 characters. The photosynthesizing ending is cute but it belongs to the plant, and at 155 characters the line is close to the cap with a long final word slowing the punchline.
- Revision: reordered the evidence (plant first, keyboard second), cut "this morning's", and replaced the ending with filing for custody of the kettle, so the last words are the joke and the mug keeps its own voice.
- Re-ran `MAKEFUN_OUTPUT_DIR=/tmp/mug-refill-v1-out python3 main.py`; final output is 136 characters, verified under 159.

## Verification

After the revision the entry was run once more and the output file read back: it prints the final line exactly as above, one line, in the mug's voice, with the time, the grievance and the threat all landing in one breath.
