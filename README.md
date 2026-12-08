# builder-consultants

One Quarto book, two builds: **Management Consulting** (STRAT 325) and **Product Management**
(MSB 341 and MBA 693R). The chapters are shared. Each flavor's title, course number and colors are
in `_quarto-consulting.yml` / `_quarto-product.yml` and `theme-*.scss`.

    quarto preview --profile consulting
    quarto render --profile consulting && quarto render --profile product

## Where a difference goes

| Difference | Where it goes |
|---|---|
| A word (client vs. user and customer) | a key in `_quarto-<profile>.yml`, used as `{{< meta client >}}` |
| A section inside a shared chapter | `consulting/_NN-name.qmd` and `product/_NN-name.qmd`, included inside `content-visible when-profile` blocks |
| A whole chapter | `consulting/` or `product/`, listed only in that profile's chapter list |
| Everything else | `chapters/`, shared, listed in both |

A difference goes in a flavor file only when the content differs, not just the examples.

Pushing to `main` builds both and publishes them to GitHub Pages under `/consulting/` and `/product/`.
