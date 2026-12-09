# Verification note — shell-resolved residual certificate for the single-loop operator

*Added 2026-11-11. This note records what was checked, how, and what is still open. The
package itself is in [`package/`](package/): it was produced with ChatGPT assistance by
Jeromie Beasley, and the three files it imports are copied from this repository at commit
`3422e89`. Nothing here changes a number in the library.*

## What the package claims

Two things. First, a sharper way to certify the gap: instead of charging the whole return from
the discarded sector at the cheapest omitted electric energy, solve the first omitted shell
explicitly and bound only the residual. Second, concrete certificates for the single-loop
operator at λ/α = 100, with gap lower bounds of 18.41 at 136 retained states and 19.31 at 153,
where the method already in the library needs its full 351-state block to reach 19.36077.

## Provenance

* `package/upstream/su3_character_certificate.py` is byte-identical to
  `paper/2026-09-08/su3/su3_character_certificate.py` at `3422e89`.
* `package/upstream/two_plaquette_19.py` and `package/upstream/two_plaquette_certificate.py` are
  byte-identical to `research/yang_mills_2026_09_09/scripts/` at the same commit.
* `sha256sum -c package/SHA256SUMS.txt` passes for all nine files.

So the calculation runs against this repository's own operator and exact-arithmetic machinery,
not a paraphrase of it.

## Reproduction

```sh
cd research/2026-11-11/shell_resolved_certificate/package
python3 verify_one_loop.py        # 1.5 s
python3 verify_two_plaquette.py   # 0.2 s
```

Both reproduce `recorded_results.txt` exactly: `14|57 → 9,2,2,1`, `15|57 → 8,1,1,1`,
`15|57.9 → 8,2,2,2`, `16|57.9 → 6,2,1,1`, `16|59 → 7,2,2,2`; variational inertia
`(14, 38.7) = 1`, `(17, 38.59) = 1`, `(14, 59) = 2`; interface triple
`80000`, `10581880000/9`, `600000000`; two plaquettes `rank 14`, `speed 208`. Each script
asserts its own expected values, so a silent numerical change would fail rather than pass.

## What was checked independently

Re-running the scripts only shows self-consistency. The following were checked against
something else.

1. **The operator.** Diagonal `C₂(p,q) + 3λ`, `−λ/2` on each of the six nearest neighbours. This
   matches the representation theory: `Re χ₃ = (χ₃ + χ̄₃)/2` contributes three shift operators
   each way, characters are orthonormal, so every adjacency entry is 1 and the potential term
   gives `−λ/2` per neighbour.
2. **The two identities in `METHOD.md`.** `½‖[H,P]‖²_F = ‖B‖²_F` and
   `⅛‖[K,K*]‖²_F = ‖DB* − B*A‖²_F`, checked numerically on random blocks. `H` is self-adjoint,
   `K` is not, as claimed.
3. **The residual identity.** `B T⁻¹ B* = B X + X*B* − X*T X + R* T⁻¹ R` is correct and needs no
   Galerkin condition. (An earlier chat summary stated it as `B T⁻¹ B* = X*T X + R* T⁻¹ R`, which
   is missing the two cross terms and holds only when `X*R = 0`. The package has it right; the
   chat text does not.)
4. **The direction of every inequality.** Potential ≥ 0 gives `D ≥ C`, and `z < tail_floor(n)` is
   asserted in code, so `R*T⁻¹R ≤ R*(C − z)⁻¹R`. The computed matrix is therefore a **lower**
   bound on the Schur complement, and a lower bound with exactly one negative pivot certifies
   *at most* one level below `z`. Getting this backwards would invalidate the certificate, so it
   is worth having written down.
5. **Inertia counts by a different algorithm.** Both matrices were rebuilt and their negative
   eigenvalues counted with `numpy.linalg.eigvalsh` instead of the package's 192-bit outward
   interval elimination: crude/refined = 8/1 at (N=15, z=57), 8/2 at (15, 57.9), 6/1 at
   (16, 57.9), 7/2 at (16, 59) — identical to `recorded_results.txt`. The refined matrix also
   satisfies `L_refined ≥ L_crude` in Loewner order, as a sharper bound must.
6. **The spectrum, computed from scratch.** Diagonalising the truncations at λ = 100 gives
   `E₀ = 38.57847`, `E₁ = 57.93924` (N = 25), converging in N. The library's own certificate uses
   `z = 57.9392394`, just below `E₁`, and reports `19.36077 = 57.9392 − 38.5785`. So the claim
   that the existing 351-state certificate is stronger is correct, and the package's 18.41 and
   19.31 are consistent with the true spectrum.
7. **Interface numbers by hand.** Squared speed `80000 = 16 × 2 × 50²` — sixteen boundary states,
   two outward couplings each, `(λ/2)²`. Second-shell share `6×10⁸ / (10581880000/9) = 51.03%`,
   matching "about 51%".
8. **Two plaquettes.** `rank 14` and `speed 208` reproduce. One caveat: `∑ᵢ Mᵢᵢ/Gᵢᵢ` equals
   `tr(G⁻¹M)` only because the Gram is **diagonal** in that basis (`GRAM_DIAG` in
   `two_plaquette_19.py`). It is not a general identity and should not be quoted as one.

## Limits of the claim

* Everything certified here is the **single-loop** operator at fixed λ/α = 100. No statement is
  made about the two-plaquette model; resolving its 14 coupled directions is proposed, not done.
* The gain is per retained state, not in absolute strength: 19.31 at 153 states against 19.36077
  at 351. The library's headline number is unchanged.
* The `E₀ < 38.59` input comes from a variational inertia at N = 17 (171 states) in
  `verify_one_loop.py`. It also holds at N = 15 (checked), so pairing it with the 136-state
  certificate is legitimate, but the script does not display that step.
* Nothing here bears on volume uniformity, the thermodynamic limit or the continuum.

## Claims in the accompanying review that were not checked here

The review also asserted things about other manuscripts: an algebra error in the EP5 draft
(rank 3, `tr K² = 2`, characteristic polynomial `λ²(λ³ − λ − 1)`), reproduction of the Sun
paper's steady onset at `α₀ = 12.6961` and a transient gain of 3.5, and a scaling remark from a
black-hole manuscript. The EP5 document is not accessible from this environment, so that claim
is unverified. On the Sun paper, `12.6961` and `3.872` both appear in the published package
(`pkg/fig_suns_01.py`), so the numbers are anchored in the author's own code, but the dynamical
claims built on them were not verified. The scaling remark is true and trivial: multiplying a
Hamiltonian by a positive scalar rescales its gaps and leaves its spectral projectors unchanged.
None of it touches the Yang–Mills certificate.

## Status

An independent sharpening of an existing exact certificate, correctly executed and confined to
the finite single-loop model. Nothing in the library changes. If the method is to be used for the
two-plaquette case, the next step is the one the package proposes: resolve the 14 coupled
directions of `G⁻¹ᐟ²MG⁻¹ᐟ²` by omitted electric energy and certify the residual as here.
