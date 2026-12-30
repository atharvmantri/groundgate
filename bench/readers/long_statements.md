# Long statement fixtures (#884)

The generators give a 540-row dense statement and a 603-row statement with three rows per page.
The extra split row makes the latter 202 pages, across the 200-page OCR cap. Each is a text-layer
PDF and a scan at 144 dpi. `long_statements.py` creates each source from independently defined
integer amounts, repeated heads and page subtotals. The cell gold includes blank cells and
printed row and column labels; the ordinary reader metrics score numeric values with those keys.

The first CI reader job prints a proposed gold digest without reading the documents. Once the
pin is written in `sets/`, the generator must keep that digest. The CI reader job exercises the
same largest source with a bounded fake OCR program and a lowered test page cap, and the largest
text-layer source with the outer response limit. These tests observe the existing limit paths;
the complete real reader run records any refusal at its actual configured limits.

The full reader bench on the pinned set belongs on CI CPU runners. An observed limit or timeout
is recorded beside the gold denominator; no reader policy or threshold changes from the run.
