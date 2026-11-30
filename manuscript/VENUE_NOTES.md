# Venue and format notes (Assignment 3, parts a and b)

Checked 30 Nov 2026.

## (a) Selected venue

| Item | Value |
|---|---|
| Venue | IEEE Transactions on Games (formerly IEEE Transactions on Computational Intelligence and AI in Games) |
| Publisher | IEEE (IEEE Computational Intelligence Society) |
| ISSN / E-ISSN | 2475-1502 / 2475-1510 |
| Official site | https://transactions.games/ |
| Author guidelines | https://transactions.games/submit/submission-guidelines |
| Template | https://ieeeauthorcenter.ieee.org (IEEEtran LaTeX class, also on CTAN: https://ctan.org/pkg/ieeetran) |
| Submission system | https://mc.manuscriptcentral.com/tg-ieee (ScholarOne) |
| Scope | "all scientific, technical, and engineering aspects of games", including AI for games, player modelling, game analytics; replication and negative-result papers explicitly welcome |

### Indexing verification (official source)

- Scopus Sources: https://www.scopus.com/sourceid/21101013582
  - Years covered: 2018 to 2026 (active)
  - Subject areas: Electrical and Electronic Engineering; Control and Systems Engineering; Artificial Intelligence; Software
  - CiteScore 2025: 5.7 (1,729 citations / 306 documents, 2022-2025); SJR 2025 0.551; SNIP 2025 1.456
  - Rank: Electrical and Electronic Engineering #285/1030 (72nd percentile)
- Evidence to save in `evidence/`: screenshot of the Scopus source page (taken by a group member).
- Optional second source: Web of Science Master Journal List, https://mjl.clarivate.com (search ISSN 2475-1502).

### Venues considered and rejected

| Venue | Reason |
|---|---|
| ICGA Journal (SAGE) | Best topical fit (chess), but Scopus shows "coverage discontinued" (covered 2005-2015, 2017): https://www.scopus.com/sourceid/4500151521 |
| Entertainment Computing (Elsevier) | Scopus-indexed (2009-2026, CiteScore 5.1), but broader scope (digital entertainment) and more declarations; IEEE ToG fits game AI better |
| NeurIPS (venue of the reproduced paper) | Scopus-indexed (CiteScore 20.0) but 2026 deadline passed and it targets novel methods, not reproductions |

## (b) Format requirements (from the official guidelines)

| Requirement | IEEE ToG rule | Our plan |
|---|---|---|
| Article type | Short paper: "new ... results/simulations/experiments on previously published work" | Short paper (reproduction study) |
| Length | Short paper 6 pages, two-column IEEE format; references count; $200/page over-length charge if accepted beyond limit | At most 6 pages |
| Template | IEEE Transactions (IEEEtran LaTeX or Word) | IEEEtran `journal` class |
| Review | Double-anonymous since 1 Jan 2025: no names, affiliations, bios, funding acknowledgements; anonymous code links (https://anonymous.4open.science/) | Two builds: anonymous (journal) and named (GCR) |
| Abstract | 150-200 words, one paragraph, no references or abbreviations | Follow |
| Keywords | 2-5 keywords | Follow |
| References | IEEE style | IEEEtran.bst |
| Cover letter | State submission type (short paper) and that the work "has not been published elsewhere, nor is it under review" | Write in Comments to Editor-in-Chief |
| Prior publication | Must not be published or under review elsewhere; arXiv preprints allowed | Course report is not a publication |
| Fees | No submission fee; voluntary page charge after acceptance is optional | Free to submit |
| Review time | Target: decision within 3 months | Not needed for the deadline |
| AI use | IEEE policy: disclose AI-generated content in the acknowledgments | Add disclosure |
