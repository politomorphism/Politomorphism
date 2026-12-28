# What survives aggregation?

**Politomorphism · Research synthesis · 28 December 2026**  
Gabriel Florin Șerban · [Project overview](README.md) · [Working Paper XI](https://www.academia.edu/184987783/What_Counts_as_a_Meaning_of_Democracy_First_mentions_multiple_answers_and_the_urban_rural_divide_in_36_countries) · [Working Paper XII](https://www.academia.edu/185047382/What_Information_Is_Lost_When_Political_Indicators_Are_Removed_Mathematical_Separability_Partial_Identification_and_Measurement_Robustness_in_the_Politomorphism_Framework)

In Bulgaria between 2017 and 2018, judicial constraints on the executive fell by 0.033 while legislative constraints rose by 0.030. The average fell by just 0.0015. The mean absolute movement of the two components was **0.0315**. Both calculations are correct. One measures net change, the other measures how much the components moved.

The same problem arises when an archive keeps vote totals but loses links between ballots, or keeps one survey code but drops the rest. The choice of what to preserve determines which questions a later researcher can answer.

## From measurement to evidence

| Working paper | Research question | Finding or contribution |
|---|---|---|
| VI · v0.2 · Measuring Political Properties Across Systems, Symbols and Public Figures | What does each property require us to observe? | Defines the comparison, reference and time window needed for a measurement. |
| VII · v1.1 · When Does Political Differentiation Add Predictive Information? | Does between-group differentiation improve a forecast? | In the January 2023 US Speaker election, carrying the current support gap forward beat both diversity regressions in all four regions. |
| VIII · v0.2 · When Political Differentiation Changes Without a Vote Switch | Can participation alone change the result? | In 6 of 25 transitions, both regional measures moved in every region while continuing voters made no candidate switches. |
| IX · v0.1 · How Many Legislators Actually Switched? | How many people account for repeated changes? | Across three US Speaker elections, 324 changes involved 258 member–election cases and 238 distinct legislators. |
| X · v1.0 · When Deputies Vote Twice on the Same Bill | How much does a first vote add beyond a group benchmark? | On 828 comparable forecasts in Romania, the earlier personal vote was correct 757 times and the peer majority 739 times. |
| [XI · v0.3 · What Counts as a Meaning of Democracy?](https://www.academia.edu/184987783/What_Counts_as_a_Meaning_of_Democracy_First_mentions_multiple_answers_and_the_urban_rural_divide_in_36_countries) | How sensitive is a comparison to multiple answers? | Across 36 countries, equal division reduced urban–rural differentiation in 32. The result depends on the measure and eligible interviews. |
| [XII · v0.2 · What Information Is Lost When Political Indicators Are Removed?](https://www.academia.edu/185047382/What_Information_Is_Lost_When_Political_Indicators_Are_Removed_Mathematical_Separability_Partial_Identification_and_Measurement_Robustness_in_the_Politomorphism_Framework) | Can the other ten scores recover a deleted score? | Every deletion leaves ambiguity under the baseline design. Stronger restrictions can change the answer. |

These working papers reuse some of the same observations. The sequence tracks changes in the question and method. Counting papers would overstate the number of independent tests.

## Eleven operational scores

The table follows WP XII, Table 1, adapted from register v0.4. Coverage refers only to the three empirical applications in WP XII. A missing comparison leaves a score undefined.

| Code | Property | Observation required | WP XII coverage |
|---|---|---|---|
| I1 | Stability of oversight | One minus the mean absolute movement of two checks across adjacent years | Institutional panel |
| I2 | Adaptive recovery | Fraction of the initial shortfall closed by year three against a fixed reference | Formal only |
| I3 | Vulnerability | Largest positive shortfall in years zero and one, or zero | Formal only |
| I4 | Institutional checks | Mean of judicial and legislative constraints on the executive | Institutional panel |
| S1 | Resonance | Day-one difference in unaided recall between slogan and neutral wording | Formal only |
| S2 | Persistence | Day-28 recall contrast divided by the day-one contrast in separate cohorts | Formal only |
| S3 | Interpretive diversity | Probability of different coded meanings in two draws within a community, averaged across communities | Survey adaptation |
| S4 | Differentiation | Weighted squared dispersion of community distributions about their mean | Survey adaptation |
| P1 | Consistency | Share of eligible decision pairs with the same choice | Pooled legislative pairs |
| P2 | Perceived credibility | Mean valid source rating in a specified audience after comparable messages | Formal only |
| P3 | Attribution effect | Difference in private action rates with genuine and masked attribution | Formal only |

Institutional checks capture only part of autonomy. Coded meanings describe recorded responses. Pooled repeat voting cannot isolate individual motivation.

## The deletion test

```mermaid
flowchart TD
    A["Remove one score"] --> B["Group records with identical retained scores"]
    B --> C{"Can the missing value differ within a group?"}
    C -->|Yes| D["Exact recovery fails on this domain"]
    C -->|No| E["Exact recovery holds on the tested domain"]
    D --> F["Check whether a richer archive resolves the ambiguity"]
    E --> G["Test the assumptions defining the domain"]
    F --> H["Evaluate usefulness on held-out decisions"]
    G --> H
```

WP XII constructs 2,048 admissible synthetic records with two levels per score. Each deletion leaves 1,024 distinct retained vectors. Each has two possible omitted values. For values *a* and *b*, any single estimate must miss at least one by at least half their absolute difference. Under a two-way restriction connecting S1 and P3, both become recoverable on the restricted grid. The construction establishes possibility. It supplies no estimate of the prevalence of such pairs in political data.

## Three archive decisions

### Preserve institutional components

V-Dem v16, 27 European countries, 2005–2025. The table counts transitions whose mean absolute component movement exceeds the stated threshold.

| Threshold | Forced by the means | Observed with components | Unresolved from means alone |
|---:|---:|---:|---:|
| 0.005 | 227 | 248 | 313 |
| 0.010 | 150 | 173 | 390 |
| 0.020 | 78 | 91 | 462 |

At 0.010, the components reveal 23 additional crossings among the 390 unresolved cases. The theoretical upper limit of 540 concerns compatibility with the means. It carries no probability estimate.

### Preserve parliamentary group margins

```mermaid
flowchart TD
    A["Four Romanian bills · 861 paired votes"] --> B["Bill totals only"]
    A --> C["Bill and first-vote group totals"]
    A --> D["Linked votes"]
    B --> E["558–807 possible repeats"]
    C --> F["739–786 possible repeats"]
    D --> G["776 observed repeats"]
```

Interval width falls from 249 to 47, a reduction of **81.1%**. Excluding PL-x 196/2026 leaves 664 comparisons and reduces the contraction to **47.6%**. Both votes on that bill failed to reach a majority. The amount of information gained from group totals depends heavily on this case.

The WP X forecast comparison uses a smaller denominator because both rules must be available. The 18 additional correct predictions across 828 cases amount to 2.17 percentage points. Removing one group on one bill reduces the advantage to 1.24 points. Stable subgroups could explain part of it.

### Preserve multiple survey codes and response status

Afrobarometer Round 6, 43,215 interviews with a usable first code. Each interview retains its total weight. Urban and rural areas receive equal weight in the comparison.

| Question | Countries out of 36 |
|---|---:|
| Is between-area differentiation B lower at equal division than at first coding? | 32 |
| Does the share B/T fall at that endpoint? | 33 |
| Does B decline monotonically along the full mixture path? | 23 |
| Does the comparison stay strictly below its starting value for every positive mixture under all four specifications and both pairing rules? | 16 |

Nine of the 32 endpoint declines include a partial rebound. A lower endpoint can therefore coexist with an increase over part of the path. The share B/T also depends on total diversity T.

WP XI asks a separate feasibility question. With first codes fixed and uncoded weight unrestricted, identical area distributions are feasible in 22 countries. Restricting the analysis to respondents who understood the term without additional recorded translation changes the sample and reduces that count to zero. Feasibility alone gives no evidence that the underlying distributions actually coincide.

## What would strengthen the evidence?

1. **Forecast utility.** Fix the outcome, loss function and baseline before evaluation. Compare models with and without a score on the same held-out groups and later periods. Report losses even where the simpler model wins.
2. **Content validity.** Compare first coding and equal division with weights that respondents assign to their own answers. Keep independent coding and later recall separate from this comparison.
3. **Cross-class evidence.** Match institutional years to survey fieldwork in the same countries. The current I4 and S4 panels have zero countries in common, so they cannot estimate that relationship.

## Verification and citation

The WP XII v0.2 replication archive was checked on 28 December 2026. Running `python -B run.py` in a fresh extracted copy reproduced `expected.txt` and ended with `PASS WP XII v0.2`. This check starts from the archive inputs. It does not reconstruct the original individual voting links or rerun survey extraction from microdata. The command applies to the separate replication archive, outside the Engine quick start.

Sources include [V-Dem v16](https://doi.org/10.23696/vdemds26) processed by Our World in Data, Romanian Chamber of Deputies roll calls and legislative texts documented in WP X, and [Afrobarometer Round 6](https://www.afrobarometer.org/survey-resource/merged-round-6-data-36-countries-2016/). Original data licences apply.

Șerban, G. F. (2026). [What Information Is Lost When Political Indicators Are Removed? Mathematical Separability, Partial Identification and Measurement Robustness in the Politomorphism Framework](https://www.academia.edu/185047382/What_Information_Is_Lost_When_Political_Indicators_Are_Removed_Mathematical_Separability_Partial_Identification_and_Measurement_Robustness_in_the_Politomorphism_Framework). *Politomorphism Working Paper XII*, version 0.2. Working paper, not peer reviewed.
