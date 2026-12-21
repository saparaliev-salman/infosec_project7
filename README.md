# Package hallucinations in AI coding assistants
Salman Saparaliev, ComCIF24. Information Security, project 7. Solo submission.

Use Python 3.12 (tested on 3.12.16). Open a terminal in this directory. No internet, model key, downloads or third-party dependencies are needed for the analysis.

    python study.py 25
    python study.py 50
    python audit.py
    python tables.py
    python test_project.py

On Windows use py -3.12 instead of python if necessary. Open results/tables.html in a browser. The two share arguments are examples. Each run regenerates all 101 weights. Lower rates receive lower rank numbers. The custom share prints last. The bootstrap resets seed 20261221 once, then samples the historical cohort before the newer cohort. All other steps are deterministic.

## Evidence
counts.csv transcribes the total columns of Tables 7 and 8, J. Spracklen et al., USENIX Security 2025, Appendix E. Blank JS cells mean Python-only.
https://www.usenix.org/system/files/usenixsecurity25-spracklen.pdf
frontier.csv transcribes Table 2 of A. Churilov, arXiv:2605.17062v4 (9 November 2026), both blocks, in percent. Use v4 for verification.
https://arxiv.org/pdf/2605.17062v4
The authors generated the model outputs. This repository reproduces aggregate results and runs a new mixture experiment plus a local validation test. It contains no fresh API completions or original prompt-level data. No external code was copied.

inventory.csv and files.csv are frozen local metadata snapshots (module, distribution, version, no header). Each row records a mapping or a file-backed label. Keep these for exact reproduction. results/audit.csv is a diagnostic for the mapping itself. Use results/verified.csv for the 139-label experiment. On a COPY only, run python verify.py then python audit.py --capture to measure a different environment. This replaces both snapshots and changes results. Never install an unknown package to test a label.

## Presentation
Read D4 before the live session. The paper and supporting PDFs are in submission/. The separate slide deck has speaker notes. paper.tex uses IEEEtran conference mode for compilation in an IEEE-enabled LaTeX environment. The bundled PDF uses a separately rendered two-column layout. Pagination may differ. The short peer form is a solo declaration. Use the university form if supplied.

## Optional document rebuild
The experiment uses only the Python standard library. To regenerate the PDF handouts and LaTeX source with build.py, use a Linux environment with ReportLab and Liberation Serif and Sans installed in /usr/share/fonts/truetype/liberation/. The document build is separate from the results commands.
