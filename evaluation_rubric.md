# Evaluation Rubric

The six model outputs are evaluated against the manually prepared gold labels and the original paper abstracts.

## 1. Conflict Type Correctness

- Yes: The predicted conflict category matches the gold-label category.
- No: The predicted category does not match the gold-label category.

## 2. Conflicting Claim Correctness

- Yes: The output identifies the central disagreement between the two papers and does not misrepresent their conclusions.
- No: The output identifies an incorrect, incomplete, or misleading disagreement.

## 3. Explanation Quality

| Score | Evaluation criteria |
|---|---|
| 1 | Incorrect, unsupported, or misleading explanation |
| 2 | Major omissions or misunderstandings |
| 3 | Partially correct, but important details are missing |
| 4 | Accurate explanation with minor omissions |
| 5 | Accurate, clear, well-supported comparison that explains the disagreement and relevant differences in scope or methodology |

## 4. Evaluation Procedure

Each result is assessed using the same criteria. The conflict type and claim are compared with the corresponding gold label. Explanation quality is assessed using the original abstracts and the five-point rubric.

The evaluation involves human judgement and should be interpreted in the context of the small sample of three paper pairs.