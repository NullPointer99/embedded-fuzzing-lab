# Notes on Evaluating AI Tools for Software Security

## Objective
This note reflects on how AI tools can support software security testing in small development projects.

## Observed Use Cases
AI tools were useful for:
- brainstorming attack-like input cases
- suggesting missing boundary checks
- helping structure documentation
- proposing test scenarios for validation logic

## Strengths
- fast idea generation
- helpful for beginners learning security testing patterns
- useful for drafting test plans and documentation

## Limitations
- AI suggestions still need manual verification
- AI does not replace real execution of tests
- AI may suggest unrealistic or irrelevant cases without context
- actual fuzzing tools still find edge cases more systematically

## Conclusion
AI tools are useful as support for test design and documentation, but should be combined with executable testing methods such as Pytest, Hypothesis, and manual review.