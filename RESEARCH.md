# Erdős 835

Does some k>2 admit a (k+1)-coloring of the k-subsets of a 2k-set in which each (k+1)-set sees every color?
https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/835.lean
https://erdosproblems.ai/wiki/problems/set_systems/E0835
https://isitsolved.com/journal/2612.01729/erdos-835-lucas-modular-automorphism-obstruction-and

Try propagating the first-level congruence of Wang by counting incidences among unions of cycles. Check whether a symmetry assumption can be removed. Compare against all invariant-subset residue tests.

## Outcome

Theorem and proof in README.md. For a single Steiner system use the packing inequality over fixed subsets first. A deficit must occur locally by propagation through cycle labels, hence a partly occupied orbit. The conclusion forces a prime power if the system is invariant and the least residue meets the threshold. Two Codex reviews checked the core argument. The exact arithmetic check and a separate reproduction found 31 tuples through k=500 passing Wang 4.1. The subsequent comparison with https://erdosproblemaday.com/submission/8n2wrv leaves 29 for the coloring comparison.

## Attempts and next step

The modular count by itself can wrap around at higher levels. Using it only on a deficit at the first level avoids this. For k=16, q=3, m=5, r=1, a=0 is below the mean 3. The exploratory SAT script test.py (python-sat 1.9.dev27) assigns opposite signs to complementary 5-subsets of ten cycle labels, requires the six extensions of each 4-set to have sum 0 modulo 3 and fixes a monochromatic star. It finds a satisfying assignment. This is a relaxation only. Thus these conditions cannot rule out the symmetry. No inference of existence is intended.

The obstacle to a full result is that every cycle permutation may have partially occupied block orbits. Forcing many such orbits does not imply a contradiction. Next test simultaneous constraints on the same partially occupied orbits from two choices of the fixed points and the transposition identity in Bernabeu Navarrete. No matching prime-power propagation result found. Priority is uncertain.
