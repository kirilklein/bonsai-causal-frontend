# bonsai-causal-frontend

A frontend for [bonsai-causal](https://github.com/kirilklein/bonsai-causal), which estimates the effect of an exposure on outcomes from electronic health records.

**Status:** ideas only. The one thing in this repo so far is the input/output map in [`index.html`](index.html).

```mermaid
flowchart LR
    data[Patient event data<br/>MEDS format] --> bc
    study[Cohort + study definition] --> bc
    train[Model + training settings<br/>defaults work] -.-> bc
    bc[bonsai-causal] --> effects[Effect estimates]
    bc --> diag[Diagnostics]
```

## What the frontend should display

The frontend shows what went into a run and what came out. It does not show the steps in between.

1. **The study, in plain words.** The exposure, the outcomes, the inclusion and exclusion criteria, the study period, the follow-up windows and the estimand. A reader should understand the study without opening a YAML file.

2. **The cohort.** How many patients each criterion removed, how many are exposed and how many are controls, and a baseline table for the two groups.

3. **The diagnostics.** These tell the reader whether to trust the estimates, so they come before the estimates.
   - Propensity overlap between exposed and controls.
   - Calibration of the predicted probabilities.
   - Covariate balance before and after weighting.

4. **The effect estimates.** One forest plot: a row per outcome, a mark per estimator (IPW, AIPW, TMLE), each with its 95% confidence interval. The same numbers as a table to download.

5. **Validation runs.** When the outcomes are simulated with a known effect, show the estimate against the true effect.

## Open questions

- Does the frontend only read finished runs, or does it also start them?
- Does it compare runs, for example two cohort definitions for the same exposure?
