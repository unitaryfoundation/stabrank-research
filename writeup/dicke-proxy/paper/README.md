# Results-first draft: stabilizer rank of Dicke states

Private, joint work in progress with Farrokh Labib; embargoed. Nothing
here goes to any public repository or external service.

`main.tex` is the results-first version of the Dicke stabilizer-rank
paper: abstract, introduction, a Results section stating without proof
the theorems the abstract depends on, a closing subsection naming in one
sentence each the results that moved to the supplement (the vetted notes
in `../../series/`, Notes 1d, 6b, 6c, 6g, 6h, 6i, and 7), a section of
open problems, and appendices carrying every proof in full. The notes
are the source of every statement; where the long draft in
`../../stabrank-research/dicke/` differs, the notes win.

Open points are marked `\todo{...}` in the source and render in red in
the PDF. List them with

    grep -n '\\todo' main.tex

## Build

Requires tectonic (`/opt/homebrew/bin/tectonic`). From this directory:

    sh build.sh

or, by hand (600 s cap; `timeout` is absent on this machine):

    perl -e 'alarm 600; exec @ARGV' -- tectonic --keep-logs main.tex

The bibliography `refs.bib` is a copy of `../notes/series/refs.bib`.
Build products (`*.log`, `*.aux`, `*.bbl`, `*.blg`) are ignored by git;
the PDF is committed under `../drafts/` with a date prefix, not here.
