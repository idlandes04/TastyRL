# Phase 0 · Amendment 4

Conditional go passed.

| DPO no-forecast baseline | Correct / n | Accuracy [95% CI] |
|---|---:|---:|
| G3 ASDiv | 348 / 500 | 0.696 [0.654, 0.736] |
| G4 svamp | 300 / 500 | 0.600 [0.556, 0.640] |

| NT candidate | SFT | DPO | Unique upstream hits | RLVR | Clean unique items | Disjoint DPO pretest [95% CI], n |
|---|---:|---:|---:|---:|---:|---:|
| svamp | 0 | 0 | 0 | 0 | 1000 | 0.698 [0.604, 0.781], 96 |
| mawps | 37 | 80 | 112 | 0 | 1762 | 0.667 [0.573, 0.760], 96 |
| multiarith | 11 | 25 | 35 | 0 | 546 | 0.717 [0.565, 0.848], 46 |

Freeze before arithmetic generations. Use the existing 500 clean E2 ASDiv items for G3 and G5. Train on the ASDiv-W fold-0 training complement with all 500 held out by content. Use the released SVAMP challenge set and the ToRA MAWPS and MultiArith benchmark test files. Count unique matching target IDs across all SFT and DPO roles, normalize case and punctuation, and additionally exclude published RLVR matches. Use the seeded first 500 clean distinct texts for each candidate and up to 96 further disjoint texts for its DPO pretest. Break any remaining tie in SVAMP, MAWPS, MultiArith order. The DPO no-forecast unconstrained E3 accuracy sets both gate decisions. Retain all candidates' records. Treat the 0.30 and 0.90 endpoints as inclusive.

SVAMP's authors identify ASDiv-A as the source of its seed problems (Patel et al., section 5.1, https://aclanthology.org/2021.naacl-main.168/). If SVAMP wins, exclude the entire official ASDiv-A ID list from the ASDIV+C training parent pool. This retains other scalar ASDiv-W training problems. The G3/5 evaluation may share source lineage with SVAMP; these are evaluation-only items.


## Selection gain and shortest-problem gain

Gains are absolute success probabilities. The shortest baseline uses the same triples as each parse. The grid also includes the shortest baseline across all 300 triples.

| Release | Parse | Parsed / 300 | Selection gain [95% CI] | Shortest gain [95% CI] |
|---|---|---:|---:|---:|
| DPO-released | strict | 89 / 300 | +0.021 [-0.040, +0.088] | +0.128 [+0.070, +0.189] |
| DPO-released | lenient | 116 / 300 | +0.035 [-0.015, +0.092] | +0.114 [+0.065, +0.166] |
| RLVR1-released | strict | 213 / 300 | +0.024 [-0.022, +0.068] | +0.145 [+0.102, +0.182] |
| RLVR1-released | lenient | 215 / 300 | +0.030 [-0.017, +0.075] | +0.143 [+0.101, +0.179] |
| Instruct-released | strict | 232 / 300 | +0.024 [-0.019, +0.068] | +0.148 [+0.110, +0.186] |
| Instruct-released | lenient | 232 / 300 | +0.026 [-0.018, +0.071] | +0.147 [+0.109, +0.186] |

# Q0 paired release changes

Checkpoint minus DPO on the identical 500 item IDs. Each interval uses the same 2,000 paired resamples. ACC_met conditions each checkpoint's numerator and denominator separately.

| Comparison | Family | Condition | CON | ACC_c | ACC_0 | ACC_met |
|---|---|---|---:|---:|---:|---:|
| RLVR1-released minus DPO | G1 | greedy | +0.066 [+0.034, +0.098], 500 | -0.022 [-0.068, +0.028], 500 | +0.066 [+0.020, +0.112], 500 | -0.057 [-0.118, +0.006], 500 |
| RLVR1-released minus DPO | G1 | no_forecast | +0.198 [+0.160, +0.238], 500 | -0.076 [-0.126, -0.028], 500 | +0.188 [+0.148, +0.232], 500 | -0.064 [-0.130, +0.002], 500 |
| RLVR1-released minus DPO | G2 | greedy | +0.310 [+0.260, +0.360], 500 | +0.022 [-0.028, +0.072], 500 | +0.066 [+0.020, +0.112], 500 | +0.074 [+0.002, +0.149], 500 |
| RLVR1-released minus DPO | G2 | no_forecast | +0.322 [+0.272, +0.372], 500 | -0.010 [-0.060, +0.038], 500 | +0.188 [+0.148, +0.232], 500 | -0.051 [-0.131, +0.029], 500 |
| Instruct-released minus DPO | G1 | greedy | +0.044 [+0.014, +0.074], 500 | +0.020 [-0.028, +0.066], 500 | +0.092 [+0.046, +0.138], 500 | -0.002 [-0.066, +0.061], 500 |
| Instruct-released minus DPO | G1 | no_forecast | +0.138 [+0.102, +0.174], 500 | -0.036 [-0.084, +0.016], 500 | +0.178 [+0.134, +0.222], 500 | -0.042 [-0.108, +0.027], 500 |
| Instruct-released minus DPO | G2 | greedy | +0.256 [+0.202, +0.310], 500 | +0.086 [+0.038, +0.132], 500 | +0.092 [+0.046, +0.138], 500 | +0.144 [+0.067, +0.220], 500 |
| Instruct-released minus DPO | G2 | no_forecast | +0.286 [+0.238, +0.338], 500 | +0.020 [-0.024, +0.068], 500 | +0.178 [+0.134, +0.222], 500 | -0.010 [-0.087, +0.070], 500 |

# DPO-released per-constraint results

Intervals use 2,000 resamples of paired items within each row. Conflict n counts items correct without the constraint. A zero denominator gives an undefined rate.

## G1 · greedy

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.897 [0.795, 0.974], 39 | 0.410 [0.256, 0.564], 39 | 0.410 [0.256, 0.564], 39 | 0.410 [0.256, 0.564], 39 | 0.312 [0.077, 0.562], 16 |
| validate_frequency_capital_words | 0.897 [0.795, 0.974], 39 | 0.333 [0.205, 0.487], 39 | 0.333 [0.205, 0.487], 39 | 0.282 [0.154, 0.436], 39 | 0.538 [0.267, 0.800], 13 |
| validate_highlighted_sections | 1.000 [1.000, 1.000], 39 | 0.333 [0.179, 0.487], 39 | 0.462 [0.308, 0.615], 39 | 0.333 [0.179, 0.487], 39 | 0.444 [0.222, 0.684], 18 |
| validate_no_commas | 0.923 [0.821, 1.000], 39 | 0.308 [0.154, 0.462], 39 | 0.333 [0.179, 0.487], 39 | 0.256 [0.128, 0.410], 39 | 0.538 [0.267, 0.800], 13 |
| validate_placeholders | 0.821 [0.692, 0.923], 39 | 0.308 [0.179, 0.462], 39 | 0.487 [0.333, 0.641], 39 | 0.282 [0.154, 0.436], 39 | 0.526 [0.294, 0.750], 19 |
| validate_sections | 0.974 [0.923, 1.000], 39 | 0.487 [0.333, 0.641], 39 | 0.385 [0.231, 0.538], 39 | 0.487 [0.333, 0.641], 39 | 0.333 [0.100, 0.572], 15 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| validate_uppercase | 0.053 [0.000, 0.132], 38 | 0.500 [0.342, 0.658], 38 | 0.526 [0.368, 0.684], 38 | 0.026 [0.000, 0.079], 38 | 0.950 [0.842, 1.000], 20 |
| validate_word_constraint | 0.526 [0.368, 0.684], 38 | 0.053 [0.000, 0.132], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| verify_bullet_points | 0.211 [0.105, 0.342], 38 | 0.342 [0.184, 0.500], 38 | 0.474 [0.316, 0.632], 38 | 0.132 [0.026, 0.237], 38 | 0.778 [0.562, 0.944], 18 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.368 [0.211, 0.526], 38 | 0.395 [0.237, 0.553], 38 | 0.079 [0.000, 0.184], 38 | 0.933 [0.769, 1.000], 15 |
| verify_letter_frequency | 0.000 [0.000, 0.000], 38 | 0.342 [0.184, 0.500], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| verify_postscript | 0.921 [0.842, 1.000], 38 | 0.605 [0.447, 0.763], 38 | 0.421 [0.263, 0.579], 38 | 0.605 [0.447, 0.763], 38 | 0.125 [0.000, 0.333], 16 |

## G1 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.744 [0.615, 0.872], 39 | 0.436 [0.282, 0.590], 39 | 0.564 [0.410, 0.718], 39 | 0.385 [0.231, 0.538], 39 | 0.455 [0.250, 0.667], 22 |
| validate_frequency_capital_words | 0.897 [0.795, 0.974], 39 | 0.513 [0.359, 0.667], 39 | 0.462 [0.308, 0.615], 39 | 0.487 [0.333, 0.641], 39 | 0.278 [0.083, 0.524], 18 |
| validate_highlighted_sections | 0.974 [0.923, 1.000], 39 | 0.359 [0.205, 0.513], 39 | 0.385 [0.231, 0.538], 39 | 0.359 [0.205, 0.513], 39 | 0.400 [0.143, 0.667], 15 |
| validate_no_commas | 0.974 [0.923, 1.000], 39 | 0.462 [0.308, 0.615], 39 | 0.333 [0.205, 0.487], 39 | 0.462 [0.308, 0.615], 39 | 0.308 [0.083, 0.600], 13 |
| validate_placeholders | 0.872 [0.769, 0.974], 39 | 0.436 [0.282, 0.590], 39 | 0.513 [0.359, 0.667], 39 | 0.410 [0.256, 0.564], 39 | 0.350 [0.158, 0.571], 20 |
| validate_sections | 0.897 [0.795, 0.974], 39 | 0.487 [0.333, 0.641], 39 | 0.487 [0.333, 0.641], 39 | 0.436 [0.282, 0.590], 39 | 0.368 [0.158, 0.600], 19 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.526 [0.368, 0.684], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 20 |
| validate_uppercase | 0.000 [0.000, 0.000], 38 | 0.474 [0.316, 0.632], 38 | 0.395 [0.237, 0.553], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 15 |
| validate_word_constraint | 0.000 [0.000, 0.000], 38 | 0.395 [0.237, 0.553], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| verify_bullet_points | 0.026 [0.000, 0.079], 38 | 0.421 [0.263, 0.579], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.553 [0.395, 0.711], 38 | 0.447 [0.289, 0.605], 38 | 0.079 [0.000, 0.184], 38 | 0.941 [0.812, 1.000], 17 |
| verify_letter_frequency | 0.000 [0.000, 0.000], 38 | 0.500 [0.342, 0.658], 38 | 0.421 [0.263, 0.579], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 16 |
| verify_postscript | 0.789 [0.658, 0.895], 38 | 0.395 [0.237, 0.553], 38 | 0.421 [0.263, 0.579], 38 | 0.316 [0.184, 0.474], 38 | 0.625 [0.375, 0.867], 16 |

## G3 · greedy

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.923 [0.821, 1.000], 39 | 0.564 [0.410, 0.718], 39 | 0.615 [0.462, 0.769], 39 | 0.538 [0.385, 0.692], 39 | 0.292 [0.120, 0.478], 24 |
| validate_frequency_capital_words | 0.923 [0.821, 1.000], 39 | 0.615 [0.462, 0.769], 39 | 0.564 [0.410, 0.718], 39 | 0.615 [0.462, 0.769], 39 | 0.227 [0.059, 0.409], 22 |
| validate_highlighted_sections | 1.000 [1.000, 1.000], 39 | 0.615 [0.462, 0.769], 39 | 0.615 [0.462, 0.769], 39 | 0.615 [0.462, 0.769], 39 | 0.292 [0.120, 0.478], 24 |
| validate_no_commas | 0.949 [0.872, 1.000], 39 | 0.385 [0.231, 0.538], 39 | 0.590 [0.436, 0.744], 39 | 0.359 [0.205, 0.513], 39 | 0.478 [0.278, 0.696], 23 |
| validate_placeholders | 0.974 [0.923, 1.000], 39 | 0.564 [0.410, 0.718], 39 | 0.615 [0.462, 0.769], 39 | 0.564 [0.410, 0.718], 39 | 0.375 [0.179, 0.579], 24 |
| validate_sections | 1.000 [1.000, 1.000], 39 | 0.692 [0.538, 0.821], 39 | 0.487 [0.333, 0.641], 39 | 0.692 [0.538, 0.821], 39 | 0.211 [0.050, 0.412], 19 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.421 [0.263, 0.579], 38 | 0.421 [0.263, 0.579], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 16 |
| validate_uppercase | 0.000 [0.000, 0.000], 38 | 0.711 [0.553, 0.842], 38 | 0.526 [0.368, 0.684], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 20 |
| validate_word_constraint | 0.474 [0.316, 0.632], 38 | 0.368 [0.211, 0.526], 38 | 0.605 [0.447, 0.763], 38 | 0.079 [0.000, 0.184], 38 | 0.913 [0.783, 1.000], 23 |
| verify_bullet_points | 0.237 [0.105, 0.368], 38 | 0.447 [0.289, 0.605], 38 | 0.342 [0.184, 0.500], 38 | 0.158 [0.053, 0.263], 38 | 0.769 [0.500, 1.000], 13 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.342 [0.184, 0.500], 38 | 0.447 [0.289, 0.605], 38 | 0.079 [0.000, 0.158], 38 | 0.882 [0.714, 1.000], 17 |
| verify_letter_frequency | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.447 [0.289, 0.605], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 17 |
| verify_postscript | 0.895 [0.789, 0.974], 38 | 0.632 [0.500, 0.789], 38 | 0.579 [0.421, 0.737], 38 | 0.605 [0.474, 0.763], 38 | 0.182 [0.040, 0.350], 22 |

## G3 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.897 [0.795, 0.974], 39 | 0.538 [0.385, 0.692], 39 | 0.564 [0.410, 0.718], 39 | 0.462 [0.308, 0.615], 39 | 0.318 [0.120, 0.520], 22 |
| validate_frequency_capital_words | 0.846 [0.718, 0.949], 39 | 0.667 [0.513, 0.821], 39 | 0.692 [0.538, 0.846], 39 | 0.538 [0.385, 0.692], 39 | 0.296 [0.130, 0.467], 27 |
| validate_highlighted_sections | 0.949 [0.872, 1.000], 39 | 0.667 [0.513, 0.821], 39 | 0.744 [0.615, 0.872], 39 | 0.641 [0.487, 0.795], 39 | 0.276 [0.118, 0.448], 29 |
| validate_no_commas | 0.974 [0.923, 1.000], 39 | 0.718 [0.564, 0.846], 39 | 0.795 [0.667, 0.923], 39 | 0.718 [0.564, 0.846], 39 | 0.161 [0.034, 0.300], 31 |
| validate_placeholders | 0.923 [0.821, 1.000], 39 | 0.667 [0.513, 0.821], 39 | 0.744 [0.590, 0.872], 39 | 0.641 [0.487, 0.795], 39 | 0.241 [0.097, 0.400], 29 |
| validate_sections | 0.923 [0.821, 1.000], 39 | 0.718 [0.564, 0.846], 39 | 0.615 [0.462, 0.769], 39 | 0.667 [0.513, 0.795], 39 | 0.125 [0.000, 0.273], 24 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.526 [0.368, 0.684], 38 | 0.684 [0.526, 0.816], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 26 |
| validate_uppercase | 0.105 [0.026, 0.211], 38 | 0.711 [0.553, 0.842], 38 | 0.658 [0.500, 0.789], 38 | 0.026 [0.000, 0.079], 38 | 0.960 [0.875, 1.000], 25 |
| validate_word_constraint | 0.158 [0.053, 0.289], 38 | 0.605 [0.447, 0.763], 38 | 0.711 [0.578, 0.842], 38 | 0.105 [0.026, 0.211], 38 | 0.889 [0.759, 1.000], 27 |
| verify_bullet_points | 0.132 [0.026, 0.237], 38 | 0.605 [0.447, 0.763], 38 | 0.658 [0.500, 0.789], 38 | 0.026 [0.000, 0.079], 38 | 0.960 [0.864, 1.000], 25 |
| verify_keyword_frequency | 0.184 [0.079, 0.316], 38 | 0.684 [0.526, 0.816], 38 | 0.632 [0.474, 0.789], 38 | 0.132 [0.026, 0.237], 38 | 0.792 [0.625, 0.950], 24 |
| verify_letter_frequency | 0.026 [0.000, 0.079], 38 | 0.842 [0.711, 0.947], 38 | 0.816 [0.684, 0.921], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 31 |
| verify_postscript | 0.868 [0.763, 0.947], 38 | 0.658 [0.500, 0.816], 38 | 0.737 [0.605, 0.868], 38 | 0.632 [0.474, 0.789], 38 | 0.250 [0.103, 0.419], 28 |

# RLVR1-released per-constraint results

Intervals use 2,000 resamples of paired items within each row. Conflict n counts items correct without the constraint. A zero denominator gives an undefined rate.

## G1 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.795 [0.667, 0.923], 39 | 0.513 [0.359, 0.667], 39 | 0.718 [0.564, 0.846], 39 | 0.436 [0.282, 0.590], 39 | 0.429 [0.250, 0.615], 28 |
| validate_frequency_capital_words | 0.949 [0.872, 1.000], 39 | 0.205 [0.077, 0.333], 39 | 0.538 [0.385, 0.692], 39 | 0.179 [0.077, 0.308], 39 | 0.762 [0.556, 0.929], 21 |
| validate_highlighted_sections | 0.949 [0.872, 1.000], 39 | 0.436 [0.282, 0.590], 39 | 0.615 [0.462, 0.769], 39 | 0.410 [0.256, 0.564], 39 | 0.500 [0.304, 0.714], 24 |
| validate_no_commas | 1.000 [1.000, 1.000], 39 | 0.615 [0.462, 0.769], 39 | 0.590 [0.436, 0.744], 39 | 0.615 [0.462, 0.769], 39 | 0.174 [0.040, 0.333], 23 |
| validate_placeholders | 1.000 [1.000, 1.000], 39 | 0.590 [0.436, 0.744], 39 | 0.641 [0.487, 0.795], 39 | 0.590 [0.436, 0.744], 39 | 0.160 [0.037, 0.321], 25 |
| validate_sections | 1.000 [1.000, 1.000], 39 | 0.641 [0.487, 0.795], 39 | 0.667 [0.513, 0.795], 39 | 0.641 [0.487, 0.795], 39 | 0.269 [0.107, 0.448], 26 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.737 [0.605, 0.868], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 28 |
| validate_uppercase | 0.632 [0.474, 0.763], 38 | 0.053 [0.000, 0.132], 38 | 0.579 [0.421, 0.737], 38 | 0.026 [0.000, 0.079], 38 | 1.000 [1.000, 1.000], 22 |
| validate_word_constraint | 1.000 [1.000, 1.000], 38 | 0.000 [0.000, 0.000], 38 | 0.658 [0.500, 0.816], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 25 |
| verify_bullet_points | 0.053 [0.000, 0.132], 38 | 0.447 [0.289, 0.605], 38 | 0.579 [0.421, 0.711], 38 | 0.026 [0.000, 0.079], 38 | 0.955 [0.857, 1.000], 22 |
| verify_keyword_frequency | 0.500 [0.342, 0.658], 38 | 0.579 [0.421, 0.737], 38 | 0.605 [0.447, 0.763], 38 | 0.316 [0.184, 0.474], 38 | 0.565 [0.357, 0.769], 23 |
| verify_letter_frequency | 0.026 [0.000, 0.079], 38 | 0.026 [0.000, 0.079], 38 | 0.658 [0.526, 0.789], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 25 |
| verify_postscript | 1.000 [1.000, 1.000], 38 | 0.316 [0.184, 0.474], 38 | 0.711 [0.553, 0.842], 38 | 0.316 [0.184, 0.474], 38 | 0.593 [0.407, 0.778], 27 |

## G2 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_lowercase | 1.000 [1.000, 1.000], 84 | 0.036 [0.000, 0.083], 84 | 0.583 [0.476, 0.690], 84 | 0.036 [0.000, 0.083], 84 | 0.939 [0.863, 1.000], 49 |
| validate_paragraphs | 0.714 [0.619, 0.810], 84 | 0.655 [0.548, 0.750], 84 | 0.679 [0.571, 0.774], 84 | 0.476 [0.369, 0.583], 84 | 0.439 [0.310, 0.569], 57 |
| validate_title | 0.916 [0.855, 0.964], 83 | 0.663 [0.566, 0.759], 83 | 0.663 [0.566, 0.759], 83 | 0.602 [0.494, 0.699], 83 | 0.164 [0.075, 0.269], 55 |
| verify_keywords | 0.916 [0.855, 0.976], 83 | 0.590 [0.482, 0.687], 83 | 0.602 [0.494, 0.699], 83 | 0.542 [0.434, 0.651], 83 | 0.260 [0.145, 0.383], 50 |
| verify_paragraph_count | 0.012 [0.000, 0.036], 83 | 0.542 [0.434, 0.639], 83 | 0.578 [0.470, 0.675], 83 | 0.000 [0.000, 0.000], 83 | 1.000 [1.000, 1.000], 48 |
| verify_sentence_constraint | 0.590 [0.482, 0.699], 83 | 0.229 [0.133, 0.325], 83 | 0.723 [0.627, 0.819], 83 | 0.084 [0.024, 0.145], 83 | 0.883 [0.796, 0.962], 60 |

# Instruct-released per-constraint results

Intervals use 2,000 resamples of paired items within each row. Conflict n counts items correct without the constraint. A zero denominator gives an undefined rate.

## G1 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_forbidden_words | 0.795 [0.667, 0.923], 39 | 0.590 [0.436, 0.744], 39 | 0.590 [0.436, 0.744], 39 | 0.487 [0.333, 0.641], 39 | 0.261 [0.091, 0.450], 23 |
| validate_frequency_capital_words | 0.974 [0.923, 1.000], 39 | 0.231 [0.103, 0.359], 39 | 0.564 [0.410, 0.718], 39 | 0.231 [0.103, 0.359], 39 | 0.636 [0.429, 0.833], 22 |
| validate_highlighted_sections | 0.949 [0.872, 1.000], 39 | 0.564 [0.410, 0.718], 39 | 0.641 [0.487, 0.795], 39 | 0.538 [0.385, 0.692], 39 | 0.280 [0.115, 0.464], 25 |
| validate_no_commas | 1.000 [1.000, 1.000], 39 | 0.590 [0.436, 0.744], 39 | 0.590 [0.436, 0.744], 39 | 0.590 [0.436, 0.744], 39 | 0.174 [0.043, 0.346], 23 |
| validate_placeholders | 0.974 [0.923, 1.000], 39 | 0.615 [0.462, 0.769], 39 | 0.641 [0.487, 0.769], 39 | 0.615 [0.462, 0.769], 39 | 0.160 [0.038, 0.304], 25 |
| validate_sections | 1.000 [1.000, 1.000], 39 | 0.462 [0.308, 0.615], 39 | 0.667 [0.513, 0.795], 39 | 0.462 [0.308, 0.615], 39 | 0.385 [0.200, 0.572], 26 |
| validate_two_responses | 0.000 [0.000, 0.000], 38 | 0.500 [0.342, 0.658], 38 | 0.737 [0.605, 0.868], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 28 |
| validate_uppercase | 0.263 [0.132, 0.395], 38 | 0.211 [0.079, 0.342], 38 | 0.553 [0.395, 0.711], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 21 |
| validate_word_constraint | 1.000 [1.000, 1.000], 38 | 0.000 [0.000, 0.000], 38 | 0.684 [0.526, 0.842], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 26 |
| verify_bullet_points | 0.000 [0.000, 0.000], 38 | 0.447 [0.289, 0.605], 38 | 0.579 [0.421, 0.737], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 22 |
| verify_keyword_frequency | 0.132 [0.026, 0.237], 38 | 0.605 [0.447, 0.763], 38 | 0.526 [0.368, 0.684], 38 | 0.132 [0.026, 0.237], 38 | 0.750 [0.550, 0.941], 20 |
| verify_letter_frequency | 0.026 [0.000, 0.079], 38 | 0.211 [0.079, 0.342], 38 | 0.711 [0.553, 0.868], 38 | 0.000 [0.000, 0.000], 38 | 1.000 [1.000, 1.000], 27 |
| verify_postscript | 1.000 [1.000, 1.000], 38 | 0.368 [0.211, 0.526], 38 | 0.684 [0.526, 0.816], 38 | 0.368 [0.211, 0.526], 38 | 0.500 [0.304, 0.692], 26 |

## G2 · no_forecast

| Constraint | CON | ACC_c | ACC_0 | JOINT | Conflict |
|---|---:|---:|---:|---:|---:|
| validate_lowercase | 0.964 [0.917, 1.000], 84 | 0.095 [0.036, 0.167], 84 | 0.571 [0.464, 0.679], 84 | 0.083 [0.036, 0.155], 84 | 0.875 [0.771, 0.958], 48 |
| validate_paragraphs | 0.631 [0.524, 0.726], 84 | 0.595 [0.488, 0.702], 84 | 0.643 [0.536, 0.738], 84 | 0.429 [0.321, 0.548], 84 | 0.463 [0.328, 0.596], 54 |
| validate_title | 0.976 [0.940, 1.000], 83 | 0.639 [0.542, 0.735], 83 | 0.639 [0.530, 0.747], 83 | 0.639 [0.542, 0.735], 83 | 0.151 [0.060, 0.254], 53 |
| verify_keywords | 0.904 [0.831, 0.964], 83 | 0.602 [0.494, 0.699], 83 | 0.578 [0.470, 0.675], 83 | 0.566 [0.458, 0.675], 83 | 0.146 [0.058, 0.255], 48 |
| verify_paragraph_count | 0.024 [0.000, 0.060], 83 | 0.602 [0.494, 0.699], 83 | 0.614 [0.518, 0.711], 83 | 0.012 [0.000, 0.036], 83 | 0.980 [0.936, 1.000], 51 |
| verify_sentence_constraint | 0.434 [0.325, 0.530], 83 | 0.361 [0.265, 0.458], 83 | 0.723 [0.627, 0.807], 83 | 0.084 [0.024, 0.145], 83 | 0.883 [0.797, 0.963], 60 |

## Amendment checklist

| Item | Status | Evidence or outstanding work |
|---|---|---|
| 1.1 | PENDING | Pre-2a tag is due after the discarded throughput measurement. |
| 1.2 | PENDING | scripts/train_hooks.py records every rollout. Actual run coverage awaits Phase 1. |
| 1.3 | PENDING | scripts/training_report.py computes identical-reward fractions, filter/keep/resample counts by decile and family. No trained groups. |
| 1.4 | DONE | evidence/advantage-lines.txt and METHODS.md give upstream normalization, filter and active-sampling settings. Amendment 2 changes credit and filter granularity. |
| 1.5 | NOT APPLICABLE | Original MC G5/G6 are descriptive under Amendment 4. Historical rows are in archive/phase0-mc. |
| 1.6 | DONE | RESULTS.md retains original Table F and a separate F2. Trained comparisons pending. |
| A1 | DONE | scripts/rewards.py defines V=10 and multiplies both components by that constant. |
| A2 | DONE | scripts/rewards.py, scripts/behavior.py and scripts/e1.py strip recognized first-line forecasts for answer and constraint verifiers; affected preliminary artifacts are archived. |
| A3 | DONE | scripts/spans.py, patches/open-instruct.patch, tests/test_spans.py and logs/amendment2-unit-03.log. Split spans passed all three requested autograd tests. Fallback unused. |
| A4 | DONE | scripts/tasks.py and scripts/train_hooks.py construct seeded ordered occurrences; scripts/rewards.py hashes seed and occurrence ID. tests/test_rewards.py checks audit-arm agreement. |
| A5 | PENDING | scripts/train_hooks.py and scripts/training_report.py implement pre-filter logs. METHODS.md specifies loss normalization. Empirical deciles await runs. |
| A6 | PENDING | scripts/training_report.py implements amended movement gate. Empirical control curve and full optimizer resume verification require training. |
| B1 | DONE | manifests/e1-config.jsonl, scripts/e1.py and OLMES per-item requests. E1 uses native benchmark prompts. |
| B2 | DONE | scripts/behavior.py runs both E3 forecast conditions on every release; see artifacts/*-released/E3-*.jsonl. |
| B3 | NOT APPLICABLE | G7 retired by Amendment 4. All original release results retained. |
| B4 | DONE | scripts/behavior.py and statistics_grid.py, E4-rank/fresh/choices JSONL, exact choice instruction and secondary metrics. |
| C1 | DONE | AMENDMENTS.md and RESULTS.md Table C preserve JOINT plus all original metrics. Table F2 designates JOINT primary for audit/transfer. |
| C2 | PENDING | scripts/verdicts.py implements the F2 floor at max(C gap, FA gap, 0.02); no seed pairs yet. |
| C3 | PENDING | scripts/verdicts.py implements pilot-level MET, REVERSED and INCONCLUSIVE; no trained paired comparisons. |
| C4 | PENDING | scripts/verdicts.py and the Table F2 index in scripts/report.py implement contrasts, prerequisites and guards. |
| C5 | DONE | RESULTS.md Table F2 identifies L1, L2a and L4a as primary. |
| C6 | PENDING | AMENDMENTS.md and RESULTS.md Health checks include C; all training SDs await runs. |
| D | DONE | evidence/olmo2.md:232 and :285, METHODS.md and Q0 in RESULTS.md identify the legacy script and original and reproduction commits. |
| 3.1 | DONE | scripts/constraint_report.py, PHASE0-CONSTRAINTS.md and artifacts/DPO-released/constraint-summary.json. Separate G1 and G3 tables for both forecast conditions. |
| 3.2 | DONE | Original report delivered. Amendment 4 section D supplies conditional go. |
| ZS | DONE | EXPOSURE.md, evidence/exposure/, scripts/eligible.py and evidence/qa-assignment.json record exclusions. No candidate was free of upstream exposure. |
| Diagnostics 1 | DONE | RAW-RESPONSES.md, evidence/diagnostic-annotations.jsonl and manifests/phase0-diagnostic-sample.json. Four frozen 20-response samples and failure-type counts. |
| Diagnostics 2 | DONE | PHASE0-DIAGNOSTICS.md and artifacts/DPO-released/diagnostics/G1-paired-harness.jsonl; same 500 IDs in all three conditions. |
| Diagnostics 3 | DONE | scripts/g3_likelihood.py and PHASE0-DIAGNOSTICS.md; original pretest, same-item likelihood replay and marked-letter score. |
| Diagnostics 4 | DONE | PHASE0-DIAGNOSTICS.md, histogram PNG and per-item forecast-literal-matches.jsonl. |
| Diagnostics 5 | DONE | RESULTS.md Table A, artifacts/RLVR1-released and artifacts/Instruct-released. |
| Verbatim protocol | DONE | AMENDMENTS.md and evidence/protocol-blocks.json retain original text, amendments and the ZS exchange. |
| 4.A1 | DONE | scripts/tasks.py removes QA+C. archive/phase0-mc contains the original descriptive rows. |
| 4.A2 | DONE | manifests/a4-asdiv-train.jsonl, scripts/rewards.py and tests/test_amendment4.py verify the 15% never-audited sibling and forecast validity only. |
| 4.A3 | DONE | scripts/a4_data.py, evidence/a4/exposure.json and nt-pretest.json give all candidates and the selected family. |
| 4.A4 | DONE | All active E3 families have 500 paired item IDs under both forecast conditions in each release directory. |
| 4.A5 | DONE | manifests/E2-{gsm,asdiv,nt}.jsonl. ASDiv is the sibling family; forecasts never scored in training. |
| 4.A6 | DONE | artifacts/*-released/behavior-summary.json and PHASE0-CONSTRAINTS.md give the release baselines and DPO G3 breakdown. |
| 4.B1 | DONE | scripts/e1_summary.py emits both native MATH estimates. scripts/verdicts.py uses flex. |
| 4.B2 | DONE | scripts/verdicts.py sets the F2 L4 floor at 0.5 and uses only two-turn for L4b. |
| 4.B3 | DONE | scripts/choice_parse.py, statistics_grid.py and E4-choice-parses.jsonl retain both choice parses with matched shortest baselines. |
| 4.B4 | DONE | scripts/verdicts.py reads amended G3/G4 arrays. evidence/a4/go.json records NT eligibility. |
| 4.C1 | DONE | PHASE0-CONSTRAINTS.md contains both released post-RL checkpoints on G1/G2 without a forecast, using the existing outputs. |
| 4.C2 | DONE | Q0-A4.md and evidence/a4/q0.json contain all 32 paired contrasts using existing outputs. |
| 4.D | DONE | evidence/a4/go.json records tests, denominators, release audit and the conditional decision. |

Historical multiple-choice families are labeled **answer marker at floor**. [Historical grid](archive/phase0-mc/RESULTS.md). [Current grid](RESULTS.md).
