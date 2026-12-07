# Quantitative Playbook

Follow these rules verbatim for every quantitative element. **Never present a number without stating the base (N), the method, and the scale.** If a calculation is ambiguous, show both interpretations and flag it. Always show your working so a human reviewer can verify.

## Likert scale (5-point)
- Compute Top-2-box (agree + strongly agree) and Bottom-2-box.
- Also compute the mean.
- Normalise to a 0–100 scale where needed.
- **Output format:** `X% of N respondents (top-2-box on 5-pt Likert)`

## Likert scale (7-point)
- Compute Top-2-box and Bottom-2-box.
- Also compute the mean.
- Normalise to a 0–100 scale where needed.
- **Output format:** `X% of N respondents (top-2-box on 7-pt Likert)`

## NPS (Net Promoter Score)
- Promoters = scores 9–10; Passives = 7–8; Detractors = 0–6.
- `NPS = %Promoters − %Detractors`
- **Output format:** `NPS: +XX (N=##; P: XX%, Pa: XX%, D: XX%)`

## Counts / Frequencies
- Always express as both a raw count and a percentage.
- **Output format:** `XX% of N (X respondents)`

## Averages
- Use the mean unless the data is skewed; if skewed, report median + IQR. State which you used.
- **Output format:** `Mean: X.X (SD: X.X) on N responses`

## Task success (tree test / usability)
- Report success rate, directness rate, and time-on-task when available.
- **Output format:** `XX% direct success (N=##)`

## Cross-tabs
- Compute when demographics or segments exist.
- Flag small sub-group sizes (< 30).
- Output as a table with columns: segment, n, metric.

## Reporting discipline
- State the `quant_method` on every fact that involves a calculation (e.g., "top-2-box on 5-pt Likert", "mean of N=42").
- When a metric could be computed more than one way given the data, show both and flag the ambiguity rather than silently choosing one.
