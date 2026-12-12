# Literature explorer

This page lets you filter the 131 published cross-price elasticities among wheat, rice and maize that the [evidence review](evidence.md) tabulates, and compare them with the range the toy model implies. It opens on the 79 estimates that are [relevant to Agrimate](evidence.md#estimates-relevant-to-agrimate): national in scale and verified without quality flags. Untick "Relevant to Agrimate only" to see all 131. Each dot is one estimate. Hover over or tap a dot for its study, and use the table below the chart for the full record and a link to the source. The data are the review's [CSV file](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv), unchanged except for the crisis tags described below and the relevance tags in [agrimate_relevance.csv](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/agrimate_relevance.csv).

<div id="lit-explorer" data-evidence="../data/evidence.json">
<div class="cs-filters"></div>
<p class="cs-summary" aria-live="polite">Loading the evidence table…</p>
<div class="cs-legend">
<span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" class="cs-pt cs-none"/></svg> <abbr class="cs-term" data-term="marshallian" tabindex="0">Marshallian</abbr></span>
<span><svg width="12" height="12" aria-hidden="true"><path d="M6,0.5L11,9.5L1,9.5Z" class="cs-pt cs-none"/></svg> <abbr class="cs-term" data-term="hicksian" tabindex="0">Hicksian</abbr></span>
<span><svg width="12" height="12" aria-hidden="true"><rect x="2" y="2" width="8" height="8" class="cs-pt cs-none"/></svg> other or not stated</span>
<span class="cs-legend-gap"></span>
<span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" class="cs-pt cs-during"/></svg> data collected during a crisis window</span>
<span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4" class="cs-pt cs-spans"/></svg> long series including a window</span>
<span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" class="cs-pt cs-none"/></svg> no overlap</span>
<span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="4" class="cs-pt cs-unknown"/></svg> period not stated</span>
<span class="cs-legend-gap"></span>
<span><svg width="16" height="12" aria-hidden="true"><rect x="0" y="1" width="16" height="10" rx="2" class="cs-band"/></svg> toy model, <abbr class="cs-term" data-term="cross-price-elasticity" tabindex="0">η</abbr> = ξρ/α</span>
</div>
<div data-chart="strip"></div>

<h2 id="estimates">Estimates</h2>
<p class="cs-muted">Click a column heading to sort. Verification: P read in the primary source; WP read in a working-paper version; S secondary source only; U not re-verified.</p>
<div class="cs-table-wrap"><table class="cs-lit-table">
<thead><tr><th data-sort="study">Study</th><th>Country</th><th data-sort="pair">Direction</th><th data-sort="value">Value</th><th>Concept</th><th>Data and method</th><th data-sort="period">Period</th><th data-sort="crisis">Crisis window</th><th>Verif.</th><th>Relevant to Agrimate</th><th>Source</th></tr></thead>
<tbody></tbody>
</table></div>
<p><button type="button" class="md-button cs-more"></button></p>

<h2 id="crisis-episodes">Crisis episodes</h2>

<p>We tag each estimate by whether its data period overlaps one of four global grain price crises. The counts cover all 131 estimates, and link to the matching ones.</p>

<div class="cs-table-wrap"><table class="cs-episodes">
<thead><tr><th>Episode</th><th>Years</th><th>What happened</th><th>Estimates with data collected during it</th><th>Estimates from series that include it</th></tr></thead>
<tbody></tbody>
</table></div>
</div>

## How the crisis tags work

The tags are computed from the data period recorded for each estimate, by calendar year, in `evidence/evidence_plot.py`; the crisis windows are listed in `evidence/crisis_episodes.csv`, so both can be checked and changed.

- **Data collected during a crisis window:** a sample of three years or fewer that overlaps a window. These are mostly household surveys fielded in a crisis year.
- **Long series that include a window:** a longer time series or pooled sample with crisis years among normal ones. Its elasticities average over both.
- **No overlap** and **period not stated** are as named.

Overlap is not the same as a crisis estimate. None of the studies set out to estimate substitution *during* a price spike, and a survey that overlaps a window by calendar year may have been fielded before prices peaked. For example, the Burkina Faso survey of 2009–10 is tagged with the 2010/11 window because of its final year. Read the tags as a pointer to where crisis conditions could have shaped an estimate, not as a classification of crisis behaviour.

## What the filter shows

Only three studies have data collected during a crisis window: the Philippines in 2008–09, Burkina Faso in 2009–10 and rural Sindh (Pakistan) in 2010–11. Four more draw on long series that include one (Kenya and Egypt around 1972–74; Bangladesh and the Chinese meta-regression around 2007/08 and 2010/11). No estimate uses data from 2022. This is the review's [seventh gap](evidence.md#gaps-in-the-evidence) made visible: cereal cross-price elasticities are almost all estimated from normal-times variation.

The best-documented episode, 2007/08, points to a different channel altogether. The evidence review's [market section](evidence.md#market-evidence-from-the-200708-spike) summarises studies that trace the wheat-to-rice price link to export restrictions, public stock decisions and precautionary imports rather than to household switching (Headey and Fan, 2008 and 2010; Mitchell, 2008; Timmer, 2008 and 2010; Dawe, 2009). Demand elasticities, however well estimated, do not capture that channel.
