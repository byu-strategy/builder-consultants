# builder-consultants

One Quarto book, two builds: **Management Consulting** (STRAT 325) and **Product Management**
(MSB 341 and MBA 693R). The chapters are shared. Each flavor's title, course number and colors are
in `_quarto-consulting.yml` / `_quarto-product.yml` and `theme-*.scss`.

    quarto preview --profile consulting
    quarto render --profile consulting && quarto render --profile product

Text for one course only:

    ::: {.content-visible when-profile="consulting"}
    ...
    :::

Pushing to `main` builds both and publishes them to GitHub Pages under `/consulting/` and `/product/`.
