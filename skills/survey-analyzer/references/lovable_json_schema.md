# survey_data.json — schema for the Lovable dashboard

`analyze_survey.py` writes one `survey_data.json` that bundles all four datasets.
The shape is **arrays of objects throughout**, so each array maps cleanly onto a
React list or chart component and each object onto one data point. Numbers are
real numbers (not strings); missing values are `null`.

```json
{
  "meta": {
    "generated_at": "2026-06-23T12:41:06+00:00",
    "source_file": "survey_wave_q2.csv",
    "total_responses": 60,
    "countries": ["Brazil", "Germany", "United States"],
    "n_likert_questions": 5,
    "n_categorical_questions": 2
  },

  "summary": {
    "Total responses": 60,
    "Countries / regions": 3,
    "Likert questions": 5,
    "Categorical questions": 2,
    "Overall Likert mean": 3.33,
    "Highest-rated question": "Q2 - Ease of use (3.65)",
    "Lowest-rated question": "Q5 - Support met my needs (2.8)",
    "Responses — United States": 20
  },

  "confidence": {
    "overall_score": 75,
    "overall_rating": "Medium",
    "questions_scored": 12,
    "flags": ["11 questions rest on modest samples (n=30–59)…"],
    "per_question": [
      { "question": "Q1 - Overall satisfaction", "type": "likert", "n": 49,
        "valid_pct": 100.0, "score": 70, "rating": "Medium",
        "why": "modest sample (n=49)" }
    ]
  },

  "likert_means": [
    { "question": "Q1 - Overall satisfaction", "mean": 3.58, "std_dev": 0.91, "n": 59 }
  ],

  "country_comparison": [
    {
      "question": "Q1 - Overall satisfaction",
      "overall": 3.58,
      "by_country": { "Brazil": 3.07, "Germany": 3.63, "United States": 3.95 }
    }
  ],

  "response_totals": [
    {
      "question": "Q1 - Overall satisfaction",
      "type": "likert",
      "options": [
        { "label": "Strongly Disagree", "count": 2, "pct": 3.4 },
        { "label": "Agree", "count": 28, "pct": 47.5 }
      ]
    }
  ]
}
```

## Field notes for the dashboard builder

- **`summary`** is an object, not an array — it's a flat key→value map of KPIs,
  ideal for a row of stat cards. Keys are human-readable labels.
- **`likert_means`** → one bar per question (sort by `mean` for a ranked view).
  `std_dev` is the sample standard deviation; `n` is the count of valid answers.
- **`country_comparison`** → grouped/clustered bars or a small-multiples view.
  `by_country` keys are exactly the country labels in `meta.countries`. A value
  is `null` when no one from that country answered — render as a gap, not zero.
- **`response_totals`** → stacked or 100%-stacked bars. `pct` is the share of
  *non-blank* answers to that question, so the options sum to ~100. For `type:
  "likert"` the options always come in scale order (Strongly Disagree → Strongly
  Agree); for `type: "categorical"` they come in descending count order.
- **`confidence`** → a reliability read on the results, not the math (which is
  exact). Use `overall_rating` for a headline badge, `flags` for caveats, and
  `per_question[].rating` to grey out or annotate low-confidence charts. Bands:
  High ≥80, Medium 60–79, Low 40–59, Very low <40.
- **Filtering**: the natural filter is country. `country_comparison.by_country`
  already holds the per-country means, so a country toggle needs no recompute.

## Suggested Lovable prompt

> Build a survey results dashboard from this `survey_data.json`. Show the
> `summary` values as stat cards across the top. Add a ranked horizontal bar
> chart of `likert_means` (by `mean`), a grouped bar chart of
> `country_comparison` with a country filter, and 100%-stacked bars for each
> `response_totals` question. Treat `null` country values as missing.
