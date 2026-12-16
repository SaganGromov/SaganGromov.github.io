# sagangromov.github.io

The bilingual academic website of Matheus Horácio: a small custom design on
Jekyll, published on GitHub Pages. The banner is drawn at random, each time a
page opens, from eight solitons; each numbered section lights up a
different level set of the potential.

## Build and preview

With Ruby 3.3 and Bundler:

    bundle install
    bundle exec jekyll serve            # http://localhost:4000/

Or exactly as the deploy workflow does, followed by the checks:

    JEKYLL_ENV=production bundle exec jekyll build
    python3 scripts/make_surfaces.py --check
    python3 scripts/check_site.py       # routes, fragments, links, downloads
    python3 scripts/serve.py            # serves _site with the real 404 page

Without Ruby, Docker is enough:

    docker run --rm -it -v "$PWD":/site -w /site -p 4000:4000 ruby:3.3.5 \
      sh -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"

Pushing to `main` builds, checks and deploys the site.

## Where things are

| To change | Edit |
|---|---|
| papers, BibTeX, home page selection | `_data/publications.yml` |
| notes, dissertation, coursework, talks, courses | `_data/documents.yml` |
| affiliation, role, email, CV files | `_data/profile.yml` |
| books and links | `_data/resources.yml` |
| buttons, labels, status words | `_data/i18n.yml` |
| section names, numbers, routes, rings | `_data/nav.yml` |
| forum fallback figures | `_data/forums.yml` |
| prose | `_pages/*.md` (English), `_pages/pt/*.md` (Portuguese) |
| colors | `_sass/_tokens.scss` |

**Add a paper.** Copy an entry of `_data/publications.yml`, give it a new `id`,
and fill in both summaries. Both research pages, the home pages, the search and
the BibTeX files follow. When a preprint is published, set `status: published`
and add `journal`, `volume`, `number`, `article` and `doi`; leave the `id` alone.

**Change the featured papers.** Set `featured: 1`, `2`, `3`, ... in the order wanted
and remove the field from the others. For the notes on the home page, use `home`
in `_data/documents.yml`.

**Pair a translation.** Put the PDF in `assets/pdf/en/` and fill in the `en:`
block (title, file, pages) of the document. `original:` names the authoritative
language. Papers and documents keep one `id` in both languages, which is what
lets the language switch stay on the same entry.

**Add a page.** Create it in `_pages/` and `_pages/pt/` with the same `ref`, the
right `lang`, and its own `permalink`. The switch and the hreflang tags follow.
Set `math: true` if it has formulas, written `$$...$$` both inline and displayed.

**Update the affiliation.** Edit `_data/profile.yml`, then the first sentence and
the `description` of `_pages/home.md` and `_pages/pt/home.md`.

**Redraw the banner.** Edit `scripts/make_surfaces.py` and run it; it writes
`_includes/surfaces/*.svg`. It needs only Python, and the site build does not run it.

**Choose the surfaces.** The draw uses the list in `_data/surfaces.yml`; delete a
line to retire a surface. A new one needs a drawing in `make_surfaces.py`, a line
in that list, its name in the `@each` of `_sass/_banner.scss`, and a paragraph in
both `_pages/colophon.md` and `_pages/pt/colophon.md`.

**Test formulas.** `tests/pages/math.md` is published only by
`bundle exec jekyll build --config _config.yml,tests/_config.math.yml -d _site-math`.

## Going back

The previous al-folio site is the tag `before-redesign`. To put it back on `main`
without rewriting history, commit its exact tree on top of the current one:

    git fetch origin --tags
    git switch main && git pull --ff-only
    git tag redesign-$(date +%Y%m%d%H%M)
    git rm -rq . && git checkout before-redesign -- . && git commit -m "Restore the previous site"
    git push origin main --tags

Its files are also kept, unpublished, in `legacy/al-folio/`; the folder can be
deleted once nobody needs it.

## Licenses

Fonts: Latin Modern, GUST Font License (`assets/fonts/`). Formulas: KaTeX, MIT
(`assets/vendor/katex/`). The old theme, al-folio, is MIT (`LICENSE`).
