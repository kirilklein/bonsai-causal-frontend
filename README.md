# bonsai-causal-frontend

A frontend for [bonsai-causal](https://github.com/kirilklein/bonsai-causal), which estimates the effect of an exposure on outcomes from electronic health records.

**Status:** the site shows the data contract and eight figure pages: selection funnel, cohort and follow-up, events per outcome, calibration, covariate balance, propensity overlap with weights, effect estimates, and the training run. All data is synthetic.

Live site: <https://kirilklein.github.io/bonsai-causal-frontend/>

## The site

| Page | Shows |
|---|---|
| [`overview.html`](overview.html) | What goes into bonsai-causal and what comes out. |
| [`index.html`](index.html) | The two stages, the three CSV files they write, and the figure each file feeds. Open a file to see its columns and example rows. |
| [`funnel.html`](funnel.html) | Selection funnel from `cohort_flow.csv`: patients left after each criterion, by criterion or by stage, with the two arms side by side. |
| [`cohort.html`](cohort.html) | Age, index date and follow-up time from `cohort_distributions.csv`, exposed against control, with a follow-up coverage curve. |
| [`events.html`](events.html) | Crude event rate per outcome and arm from `outcome_counts.csv`. Marks outcomes with few events. |
| [`calibration.html`](calibration.html) | Reliability diagram from `calibration.csv`, raw against calibrated, with the calibration error of every target. |
| [`balance.html`](balance.html) | Love plot of `covariates.csv`: imbalance per covariate, before and after weighting. |
| [`propensity.html`](propensity.html) | Mirrored histogram of `propensity_scores.csv`: exposed above, control below, raw or weighted. Below it, the weights from `weight_distributions.csv`. |
| [`effects.html`](effects.html) | Forest and volcano plot of `effects.csv`. You can load your own file; it stays in the browser. |
| [`run.html`](run.html) | For developers: the model card from `run.json` and the training curves from `training_curves.csv`. |

The contract is the set of aggregate files in [`data/`](data): nine CSV tables and `run.json`. The outputs map lists each one with its columns. bonsai-causal does not write them in this shape yet.

Run it locally:

```bash
python3 -m http.server
```

Then open <http://localhost:8000>. The pages load the CSV files with `fetch`, so they need a web server.

Regenerate the example data:

```bash
python3 scripts/generate_example_data.py
```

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
