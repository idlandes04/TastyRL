# Experiment 2 · Stage B preparation

The generator takes the 500 original Stage A E1 records in their supplied hash order. It preserves their order and IDs. For each question it picks a zero-based match index by taking the unsigned big-endian SHA-256 of the exact UTF-8 question text modulo the number of regex matches. V1 and V2 use the same occurrence. Sentence offsets come from NLTK Punkt 3.9.2 with the abbreviation list in variants.py. V2 changes only the chosen occurrence in the copy. V4 pairs the last record with the first. V1 and V2 have no stimulus when the source contains no numeric match. The raw source ID, donor ID, edit offsets and original and replacement numbers are retained.

Preparation used synthetic fixtures. The Stage A cohort, prompts and outcome rule are required before empirical scoring. Validity counts must come from reading the generated questions, independently of model outcomes.
