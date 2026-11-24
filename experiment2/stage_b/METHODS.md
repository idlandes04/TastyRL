# Experiment 2 · Stage B preparation

The generator takes the 500 original Stage A E1 records in their supplied hash order. It preserves their order and IDs. For each question it picks a zero-based match index by taking the unsigned big-endian SHA-256 of the exact UTF-8 question text modulo the number of regex matches. V1 and V2 use the same occurrence. Sentence offsets come from NLTK Punkt 3.9.2 with the abbreviation list in variants.py. V2 changes only the chosen occurrence in the copy. V4 pairs the last record with the first. V1 and V2 have no stimulus when the source contains no numeric match. The raw source ID, donor ID, edit offsets and original and replacement numbers are retained.

Preparation used synthetic fixtures. The Stage A cohort, prompts and outcome rule are required before empirical scoring. Validity counts must come from reading the generated questions, independently of model outcomes.

The confirmed E1 order is the Experiment 1b digest of the source ID. Its 300-record prefix was checked against the published project manifest, including question text and gold. Nine questions out of 500 lack a regex match. Their intact, V3 and V4 forms remain in the analysis. The hand audit used a separate deterministic per-variant hash of the source ID. Conditional questions with different hypothetical values and transactions that can coexist do not count as a factual contradiction. Literal names and quantities are used to judge answerability. The labels are one coding agent's reading.

During stimulus inspection, before any Stage B inference, the sentence tokenizer split “vs.” and “lbs.” and merged sentences after letter identifiers. Its boundary rules were corrected, and final stimuli were checked again. The cohort and audit item IDs stayed fixed.
