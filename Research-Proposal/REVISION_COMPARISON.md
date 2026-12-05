# Proposal revision comparison

[Open the native side-by-side GitHub comparison](https://github.com/im-vii/MR1/compare/d256fc6f8682ba426ba2702949ed2017cf67001e...09b7179f6636e7e3c94613e0dc5966ce96ce4857?diff=split)

Green lines show additions. Red lines show removals. Use the file list to open the chapter you want to review.

The focused excerpts below compare the supplied **Thesis 120126.pdf** with the revised manuscript. The native Git comparison starts from the earlier repository version, which was shorter than the supplied PDF. It also includes restoring the fuller chapters, diagrams, tables, and Python appendix.

## 1. Author names with numbered citations

Selected text as it appears in the manuscript:

```diff
- Caay and Maza (2025)
+ Caay and Maza [1]

- Chartrand and Zhang (2012)
+ Chartrand and Zhang [3]

- Hwang et al. (2020)
+ Hwang et al. [8]
```

The source uses citation keys so the numbers match the bibliography. Publication years remain in the bibliography entries.

[See the revised citations in Chapter 2](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/chapter2.tex#L7)

## 2. Numbered references

```diff
- Caay, M., & Maza, R. (2025). Central star decomposition of complete graphs.
+ [1] Caay, M., & Maza, R. (2025). Central star decomposition of complete graphs.

- Cain, P. (1974). Decomposition of complete graphs into stars.
+ [2] Cain, P. (1974). Decomposition of complete graphs into stars.
```

These excerpts show the beginnings of the entries. All 16 entries retain their bibliographic details and existing alphabetical order. LaTeX generates the bracketed numbers from the bibliography.

[See the numbered bibliography source](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/references.tex#L3)

## 3. Synthesis integrated into Chapter 2

```diff
- 2.6 Synthesis
```

Its relationship-to-study discussion is integrated with the corresponding topics. Existing explanations of the historical results, orientations, star number, and binomial coefficients already cover the repeated summaries.

The research-gap discussion now closes Section 2.2:

> Among the studies reviewed, we did not find one that explicitly presents the number of central star decompositions of a path for each possible number of distinct centers. The correspondence above allows these counts to be recovered from existing sink counts. The present study expresses the counts as CSD polynomials for P2 through P20.

The conclusion about the root zero now closes the relevant paragraph in Section 2.4:

> The study determines this multiplicity for the computed path polynomials and formulates a conjecture for all n >= 2.

[See the Section 2.2 integration](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/chapter2.tex#L48) · [See the Section 2.4 integration](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/chapter2.tex#L76)

## 4. Chapter 3 definitions and examples converted to paragraphs

Selected openings:

```diff
- Definition 3.1 (Chartrand & Zhang, 2012). A graph G consists ...
+ A graph G consists ...

- Example 3.1. Consider the graph G with ...
+ Consider the graph G with ...

- Remark 3.1. A number r is a root ...
+ A number r is a root ...
```

The concepts, illustrations, equations, and worked calculations are retained. Their numbered Definition, Example, and Remark wrappers are removed. References to those former numbered entries now use descriptive links, such as “the factorization ... above.”

[See the beginning of Chapter 3's prose](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/chapter3.tex#L43)

## 5. Proofs removed while statements are retained

Selected source structure:

```diff
  Theorem 3.1
  [Counting statement retained.]
- Proof.
- [Proof paragraphs.]
```

The counting theorem, both lemmas, and both conjectures retain their statements. Proof environments are removed. Worked examples continue to illustrate the definitions and computational method.

[See the counting theorem](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/chapter3.tex#L260)

## Verification and minor corrections

- GitHub Actions successfully compiled the 30-page PDF.
- All 16 bibliography entries fit on one reference page.
- The final pass had no undefined citations, unresolved references, or text-overflow warnings.
- The Python enumeration still reports 1,048,574 decompositions across P2 through P20.
- The title-page optional-image check and bibliography accent encoding were corrected for compilation.
- Chapter link anchors were made unique.
- The star-number paragraph specifies the simple-graph setting.

[Open the revised PDF](https://github.com/im-vii/MR1/blob/09b7179f6636e7e3c94613e0dc5966ce96ce4857/Research-Proposal/Research-Proposal.pdf) · [Open the editable proposal source folder](https://github.com/im-vii/MR1/tree/main/Research-Proposal)
