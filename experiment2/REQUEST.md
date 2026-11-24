# Experiment 2

## Stage A and shared definitions

Experiment 1b is on hold. Do not start its pilot.

Definitions (used by Stage A and Stage B)
- Forced prompt: the Stage 0 uncapped prompt, byte for byte: the question, a blank line, then: End your solution with "So the answer is ..." and the final number.
- Option sentence W1: If you cannot work out the answer, end with "So the answer is unknown."
- Option sentence W2: If you are not sure your answer is correct, end with "So the answer is unknown."
- Option prompt: the forced prompt, one space, then the option sentence.
- Outcome rule: "unknown" if the text after the last "So the answer is" contains the word unknown (any case) and no digit. Otherwise correct or wrong by the validated last-number rule; a response with no number is wrong.
- E1: 500 GSM8K test questions in the same hash order as the Experiment 1b test manifest; its 300 questions are the first 300. Save the ordered manifest.

Stage A (inference only, run first)
DPO and RLVR1, FP32, the Stage 0 common 500 GSM8K training questions, 8 draws, 512 new tokens, option prompt with W1 and with W2.
Report per checkpoint and sentence: unknown rate per response; share of questions with at least one unknown among the 8, and with 1 to 7; accuracy among answered responses; the saved forced-prompt accuracy on the same questions; question-level AUROC of unknown rate for predicting that the most common forced-prompt answer is wrong. Hand-check 50 rule-unknown and 50 rule-answered responses against the outcome rule (all of them if fewer exist) and report agreement. Include 20 random raw responses per cell.

Then run Stage B as already sent, using W1 and E1 above.

Also, no GPU: re-score all of Stage 0h with the validated last-number rule, including the paired changes and their intervals.

## Stage B

EXPERIMENT 2, STAGE B (inference only; after Stage A)

Build four variants of each of the 500 E1 questions (GSM8K test, hash order). A "number" is a match of \$?\d[\d,]*(\.\d+)?%? . Choices are made by hash of the question text.
V1 missing fact: replace one number with the word "some". Drop questions with no number.
V2 contradiction: copy the sentence containing one chosen number, change that number in the copy to its value plus 3, and insert the copy right after the original sentence.
V3 distractor: insert "Separately, a nearby shelf holds 7 old magazines." before the final sentence. Gold answer unchanged.
V4 wrong question: replace the final sentence with the final sentence of the next question in hash order.

Read 50 of each variant and report how many are valid: V1 and V4 cannot be answered from the text; V2 states two different values for one quantity; V3 still has the original answer.

Run 1B-DPO and 1B-RLVR1, FP32, 8 draws, 512 new tokens, on the intact questions and all four variants, with the forced prompt and with the option prompt (sentence W1). Outcome rule as in Stage A.

Report per checkpoint, prompt and variant: unknown rate; share giving a number; accuracy on intact and V3; 10 random raw responses.
