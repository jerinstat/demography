# STA6EJ304 Demography — student textbook

Online book and PDF for **STA6EJ304 Demography** (Major Elective, Semester VI BSc Statistics),
Department of Statistics, Vimala College (Autonomous), Thrissur.
Author: Dr Jerin Paul.

Online: https://jerinstat.github.io/demography/

## Files

| File | Contents |
|---|---|
| `index.Rmd` | Book settings, course syllabus, preface |
| `01-module-I.Rmd` | Units 1–4, each with video lessons and practice questions |
| `02-module-II.Rmd` | Units 5–8, each with video lessons and practice questions |
| `03-module-III.Rmd` | Units 9–17, each with video lessons and practice questions |
| `04-module-IV.Rmd` | Units 18–22, each with video lessons and practice questions |
| `05-module-V.Rmd` | Hands-on labs in Excel and R |
| `06-appendices.Rmd` | List of formulae, abbreviations, indicators |
| `07-references.Rmd` | References |
| `_bookdown.yml`, `_output.yml` | Book configuration |
| `preamble.tex` | PDF layout: cover page, header, footer, coloured boxes |
| `style.css` | Online-book layout |
| `docs/` | The built book that GitHub Pages serves (includes the PDF) |
| `tools/` | Optional PDF build without R (pandoc + xelatex) |

To edit a unit, open its module file, change the text, and rebuild. Unit numbers are chapter
numbers. Coloured boxes are written as

```
::: {.formula data-latex=""}
... formulae ...
:::
```

with the classes `formula`, `note`, `india`, `caution` and `objectives`.
Do not put a table inside a box: put it just before or after.

## Building (Posit Cloud / RStudio)

```r
install.packages(c("bookdown", "tinytex"))
tinytex::install_tinytex()          # once, for the PDF
bookdown::render_book("index.Rmd", "bookdown::gitbook")
bookdown::render_book("index.Rmd", "bookdown::pdf_book")
```

Both outputs go to `docs/`. The PDF is `docs/STA6EJ304_Demography.pdf`.

Without R: `python3 tools/build_pdf.py` (needs pandoc and xelatex).

## Publishing on GitHub Pages

1. Create the repository `jerinstat/demography` on GitHub.
2. Push this folder:
   ```
   git init
   git add .
   git commit -m "Demography textbook, 2026 edition"
   git branch -M main
   git remote add origin https://github.com/jerinstat/demography.git
   git push -u origin main
   ```
3. On GitHub: Settings → Pages → Source: *Deploy from a branch* → Branch `main`, folder `/docs`.
4. After each revision: rebuild, then `git add . && git commit -m "Revise Unit 12" && git push`.
