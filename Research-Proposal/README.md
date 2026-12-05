# Research proposal

`main.tex` builds the proposal from `chapter1.tex`, `chapter2.tex`, `chapter3.tex`, `references.tex`, and `appendix.tex`.

This revision follows the supplied **Thesis 120126.pdf**. Citations use author names with bracketed reference numbers. The 16 references retain their alphabetical order. Chapter 2 integrates the former synthesis into the related sections. Chapter 3 presents definitions and worked illustrations as prose, and the statements of the counting theorem and lemmas are retained without proofs.

Compile from this directory with:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

GitHub Actions builds and updates `Research-Proposal.pdf` after changes to the source. Open that PDF on GitHub to read it in your browser. The independently runnable enumeration program is `csd.py`.
