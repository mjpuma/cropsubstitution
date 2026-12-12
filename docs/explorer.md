# Interactive model

This page runs the toy model in your browser. Move a slider and the model reruns: the same one region, three grains and 24 steps per year as on the [results page](results.md), with the same equations as on the [mechanism page](mechanism.md). The code is a line-by-line JavaScript port of `substitution_toy.py`. At the toy's default values it reproduces the Python results to within rounding error (about 10<sup>−15</sup>).

The wheat price is imposed. It rises from the start of year 2, holds, then decays back. Rice and maize prices clear against fixed supply each step (or against supply that responds to price, if you raise the supply elasticity). Gray shading marks the rise and plateau of the shock.

<div id="toy-explorer" data-evidence="../data/evidence.json" data-literature="../literature/">
<div class="cs-controls"></div>

<div class="cs-grid4">
<figure class="cs-fig"><figcaption><b>(a)</b> Wheat price index (imposed)</figcaption><div data-chart="wheat"></div></figure>
<figure class="cs-fig"><figcaption><b>(b)</b> <abbr class="cs-term" data-term="substitution-factor" tabindex="0">Substitution factor</abbr> <i>M</i></figcaption><div data-chart="M"></div></figure>
<figure class="cs-fig"><figcaption><b>(c)</b> Price change against the <abbr class="cs-term" data-term="undisturbed-run" tabindex="0">undisturbed run</abbr> (%)</figcaption><div data-chart="price"></div></figure>
<figure class="cs-fig"><figcaption><b>(d)</b> Consumption change against the undisturbed run (%)</figcaption><div data-chart="cons"></div></figure>
</div>

<h2 id="largest-responses">Largest responses</h2>

<p>The largest change over the three years, keeping its sign. With fixed <abbr class="cs-term" data-term="supply-elasticity" tabindex="0">supply</abbr>, the price change is an upper bound for a given demand shift.</p>

<div class="cs-table-wrap"><table class="cs-peaks"></table></div>

<h2 id="implied-elasticities">Implied cross-price elasticities against the literature</h2>

<p>The toy implies a <abbr class="cs-term" data-term="cross-price-elasticity" tabindex="0">cross-price elasticity</abbr> <i>η</i> = <i>ξ ρ</i> / <i>α</i> for each direction (demand for the first crop with respect to the price of the second). The literature columns give the median of the published estimates that are <a href="../evidence/#estimates-relevant-to-agrimate">relevant to Agrimate</a>: national in scale, verified, with no quality flag, and leaving out feed models. <abbr class="cs-term" data-term="hicksian" tabindex="0">Hicksian</abbr> (compensated) estimates are the closer comparison. Wheat's own <i>α</i> enters only the two rows for wheat demand, because the toy imposes the wheat price.</p>

<div class="cs-table-wrap"><table class="cs-eta">
<thead><tr><th>Direction</th><th><abbr class="cs-term" data-term="substitutability" tabindex="0">ρ</abbr></th><th><abbr class="cs-term" data-term="inverse-demand-elasticity" tabindex="0">α</abbr></th><th>Toy η</th><th>Literature, <abbr class="cs-term" data-term="hicksian" tabindex="0">Hicksian</abbr> median</th><th>Literature, <abbr class="cs-term" data-term="marshallian" tabindex="0">Marshallian</abbr> median</th><th></th></tr></thead>
<tbody></tbody>
</table></div>
</div>

## Things to try

- **Switch substitution off.** At \(\xi = 0\) every response is exactly zero, and the toy reproduces its undisturbed run.
- **Double the wheat price.** A rise of +100% is the larger of the two cases on the [calculations page](calculations.md). The responses grow with the logarithm of the price ratio, not with the ratio itself.
- **Let supply respond.** Raising the supply elasticity lets quantities absorb part of the demand shift, so prices rise less.
- **Lower \(\alpha\) for maize.** A smaller \(\alpha\) means more elastic demand, so a larger implied elasticity and a larger response.
- **Turn on the feed channel.** Pick a region under "Feed channel" and compare a 10% wheat shock with a 50% one. Below the switching threshold the feed-heavy regions respond less than the smooth term alone; past it, regions that feed a lot of wheat (the European Union) see maize prices follow wheat closely. See [design choice 7](design-choices.md#7-food-and-feed-one-smooth-term-or-two-channels).
- **Make the shock negative.** A wheat price fall makes the factor drop below one, and rice and maize prices fall with it.

Each setting is kept in the page address, so you can bookmark a configuration or send it to someone. The download button saves the full run as a CSV file.

!!! note "What this page does not do"
    The interactive model shares every limitation of the toy: no suppliers, storage, trade network or export restrictions, one region, illustrative budget shares and an imposed wheat path. It shows how the substitution term behaves, not how markets would behave in a crisis.
