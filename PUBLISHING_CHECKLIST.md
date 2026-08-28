# Publishing checklist

The proof code and frozen certificate are self-contained. The following
repository-owner decisions remain before public release:

- choose anonymous or public identity metadata and update the README
  accordingly;
- add the paper title, DOI/ePrint/IACR URL, and version date once public;
- choose and add a software license and, if desired, a separate data license;
- add a `CITATION.cff` with the final author order and paper identifier;
- choose the final GitHub repository name and description;
- create a release tag matching the submitted manuscript/certificate version;
- archive the tagged release in Zenodo if a persistent artifact DOI is wanted.

No placeholder authorship or license was inserted because those are legal and
bibliographic choices that cannot be inferred from the local workspace. The
tracked repository contents contain no generated `outputs/` logs or local
absolute paths.
