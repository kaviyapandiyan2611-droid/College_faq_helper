# Units of Work and Bolts

## Four Units of Work

| Unit | What it builds                           | Requirements | Day | Done when               |
| ---- | ---------------------------------------- | ------------ | --- | ----------------------- |
| U1   | Web page, input checks and health page   | R1, R6       | 17  | Pass tests R1 and R6    |
| U2   | Find the correct FAQ section             | R2           | 18  | Search tests pass       |
| U3   | AI answer using only the FAQ section     | R2, R5       | 19  | Answer shows the source |
| U4   | Unknown questions, AI failure and limits | R3, R4       | 20  | Pass tests R3 and R4    |

## Build Order

A bolt is one short work cycle:

1. Plan
2. Build
3. Test
4. Review
5. Save

Order matters: U1, then U2, U3 and U4.

Do not start a unit until the previous unit passes its tests.

## Testing

- U1: Check empty input and the health page.
- U2: Check whether the correct FAQ section is found.
- U3: Check whether the AI answer uses the FAQ source.
- U4: Check unknown questions and AI failure.

## Approval

Approved by: Mrs.M.Shanmugapriya

Date: 30-12-2026
