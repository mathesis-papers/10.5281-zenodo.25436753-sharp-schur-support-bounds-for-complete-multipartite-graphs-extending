Sharp Schur support bounds for complete multipartite graphs
Extending Newton's answer to Kravitz's nonhook Schur question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using "tectonic note.tex".
Alternatively run "pdflatex note.tex" twice. All references are in note.tex.

Run "python3 check.py" with Python 3.9 or later and assertions enabled.
Only the standard library is required.

The exact integer calculation covers all 5,281 ordered pairs of partitions
of equal length and equal size in degrees 1 through 14. The program inverts
the Kostka matrix by descending lexicographic substitution. It counts
semistandard tableaux by deleting horizontal strips of the largest letter.
The interlacing inequalities enumerate precisely the possible smaller shapes.
In r variables longer shapes vanish, and the inverse expansion for weight
mu uses only shapes dominated by mu, hence of length at least r. This makes
the block of length r sufficient.

The program tests the support bound and equality criterion for each mu.
It compares all 387 expansions with r at most 6 to the sorted alternants.
For the 1,234 pairs with all prefix differences zero or one it also tests
the signed matching formula, including 8 cases with multiple intervals,
637 negative coefficients and 59 zeros.
For r from 2 through 8 a second calculation uses the alternant formula to
test all block means on the odd staircase and both sign counts on the
least-order examples. Each output row gives r, the number of block means
and the support size for the least-order example. The last row is 8 128 40320.
The proofs in the paper apply for all r.
