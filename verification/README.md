# Verification

The structural argument is given in the manuscript. Its exceptional normalized
order-25 census is checked by the separate Mathlib-only
`finitegeom-q25-certificates` package. This paper pins that public package in
`q25-certificate-pin.json` by repository commit and manifest digest.

## What each result rests on

The structural reductions are ordinary Lean proofs, but their source tree is
not part of this release. The manuscript arguments, rather than a public formal
artifact, are therefore the review surface for those reductions. The module and
declaration paths below identify the structural statements used during
development. The normalized exceptional classification has the narrower
reproducible boundary described under "The certificate package".

The development uses Lean on top of mathlib. Results are named by their labels
in the LaTeX source.

1. The projective-conjugation and quadratic-Frobenius modules construct the
   semilinear projective involution, prove the degree-two fixed-locus
   normalization, and count the N = (s² − s)/2 candidates on a fixed line.
2. The line-counting and forbidden-candidate modules prove `lem:empty-lines`,
   the exact secant-orbit count, the injective charge, and the semantic
   arc-extension conclusion in `thm:pair-criterion`.
3. The global-count module defines the finite set of fresh nonfixed Frobenius
   pairs whose union with the old arc remains an arc. It proves that this
   semantic set is the disjoint union of the carrierwise legal sets and that its
   cardinality is the abstract legal count.
4. The alternate-repair module formalizes deletion of an arbitrary selected
   nonfixed orbit, proves that the erased orbit is one semantic legal pair of the
   invariant eight-arc remainder, and supplies the certificate-free eight-repair
   baseline. Its order-five wrapper proves `cor:q25-nonexceptional-repair`.
5. The profile-envelope modules prove the five closed forms, their piecewise
   lower envelope, the semantic envelope comparison in `thm:profile-envelope`,
   and the uniform 318-repair conclusion in `cor:alternate-repair`.
6. The phase-diagram and parameterized-repair modules prove the exact maximum
   W(k) = ⌊(k−1)²/4⌋, derive the empty-carrier range from the phase inequality
   itself, and prove `thm:parameterized-repair` for semantic legal-pair finsets.
7. The collision and invisibility modules prove `prop:linewise`,
   `cor:aggregate`, the fixed-center interpretation, and the cross-pair estimate
   `eq:cross-invisible`.
8. Separate profile modules prove the lower bounds 5 and 4 for f = 0 and f = 4.
   For f = 2, residual composition certificates prove the lower bound 32 on all
   1189 representatives; orbit–stabilizer, strict-composition and
   exhaustive-dispatch modules prove attainment and equality-orbit exhaustion in
   the package's normalized coordinate model. The proof of `prop:f2` carries
   these conclusions through both normalizations. The order-five
   alternate-repair module and the paper-level parity split then give `thm:q25`
   and `cor:q25-uniform-repair`.
9. The orbit-saturation module proves the denominator-free inequality
   2s(s−1) ≤ (k−1)² used in `cor:saturation`. The final ceiling notation and the
   geometric case split are paper proofs.

`cor:clebsch-pair-extension` is a manuscript-level specialization of the
semantic carrier count to (s, f, e) = (11, 6, 0). Its arithmetic and the
observation M = 0 are printed in full; no separate Lean terminal is claimed for
the number 4180.

| Source module                                                      | Paper-facing declaration or role                                                                                      |
| ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| `FiniteGeom/BaerCompletion/PairExtension.lean`                     | `quadraticBaer_pairExtension_lowerBound`                                                                              |
| `RelativeConicArcs/QuadraticForbidden.lean`                        | `exists_quadratic_pair_extension`                                                                                     |
| `RelativeConicArcs/QuadraticGlobalCount.lean`                      | `card_globalLegalPairs_eq_legalCount`                                                                                 |
| `RelativeConicArcs/AlternateOrbitRepair.lean`                      | `eight_le_alternateLegalPairs_of_seven_le`                                                                            |
| `RelativeConicArcs/AlternateOrbitRepairProfileEnvelope.lean`       | five closed forms and the piecewise profile envelope                                                                  |
| `RelativeConicArcs/AlternateOrbitRepairProfileEnvelopeResult.lean` | `profileEnvelope_le_card_globalLegalPairs_of_card_eight`, `three_hundred_eighteen_le_alternateLegalPairs_of_seven_le` |
| `RelativeConicArcs/AlternateOrbitRepairPhaseDiagram.lean`          | `exists_profile_attaining_worstObstruction`, `phase_profile_product_lowerBound`                                       |
| `RelativeConicArcs/ParameterizedAlternateOrbitRepair.lean`         | `card_alternateLegalPairs_ge_of_phase`                                                                                |
| `RelativeConicArcs/QuadraticInvisible.lean`                        | aggregate equality/excess and fixed-center criteria                                                                   |
| `FiniteGeom/BaerCompletion/OrbitSaturation.lean`                   | `orbitSaturation_quadratic_bound_of_split`                                                                            |

## Axioms

The scoped structural builds and the sealed certificate package's
declaration-level axiom audits report exactly `propext`, `Classical.choice` and
`Quot.sound`, the standard classical quotient profile inherited from mathlib. No
public theorem depends on an admitted proof, a custom axiom, or `native_decide`.
The finite leaves supporting `prop:f2` use kernel `decide`. The certificate
terminal is the normalized classification; the passage to semantic arcs is the
manuscript proof and does not rely on a count of semantic arcs.

The certificate aggregate exposes `PairCertificate.allRows`,
`ResidualMinimumOrbits.card_minimumOrbitUnion`, and the two normalized
exhaustion terminals in `Exhaustion.lean`:
`Exhaustion.mem_minimumOrbitUnion_of_normalized_card_eq_32` and
`Exhaustion.card_ge_33_of_not_mem_minimumOrbitUnion`.

## Evidence manifest

The paper prints the SHA-256 of `SHA256SUMS`, which lists this file and
`q25-certificate-pin.json`. The pin fixes the certificate package by commit and
by the digest of its own `MANIFEST.json`, so the cited artifact is a
content-addressed source tree rather than a moving branch. The package pins
Lean 4.32.0-rc1 and mathlib revision `571b8a8e5421`. `SHA256SUMS` does not
list the manuscript, its PDF or `verify_release.py`, which checks them. From the
repository root:

```text
sha256sum -c verification/SHA256SUMS
```

## The certificate package

Artifact locator:

```text
https://github.com/tavisrudd/finitegeom-q25-certificates
commit d4e910cf01819a8678fd84422bb18fe23f4d6695
MANIFEST.json sha256 4f3d252a453c7217a8a8aaf7b27374794396e2d0b4101c7c8b85683deaa52292
```

The package gate checks all normalized rows in the two-fixed-point slice.  It
proves the lower bound 32, the exact five equality witnesses, the orbit sizes
200, 400, 400, 200, 400 and their disjoint union of size 1,600, and the strict
bound 33 outside that union.  The package's concrete coordinate model is its
formal boundary.  The two projective normalizations and the transport back to
semantic arcs are arguments in the manuscript; this pin does not claim a
separate Lean compatibility theorem for them.

The generated forest is proposed data checked by proved predicates.  The line
and carrier tables instantiate shared sound checkers.  The residual transport,
dispatch, and conclusion leaves also contain row-specific point equalities,
bad-triple witnesses, and literal links to canonical representatives.  These
are kernel checked, but their review surface grows with the rows; the package
does not replace the literal links with a proved canonicalization algorithm.

The paper-only release check is:

```text
make check
```

It scans every public text file for private paths and process vocabulary,
validates the metadata and certificate pin, compares the hash printed in the
paper with `SHA256SUMS`, builds the manuscript in a clean
temporary directory, rejects TeX warnings, and requires the tracked PDF to
match that build byte for byte.

To add a source-only check of an existing certificate checkout, run:

```text
nix develop .#manuscript --command python3 verification/verify_release.py \
  --certificate-root /path/to/finitegeom-q25-certificates
```

This compares the checkout commit and `MANIFEST.json` digest with the paper's
pin. It does not build the certificate package, so it is an identity check and
not a substitute for the full kernel build.

From a checkout of the pinned certificate package, the independent full
package command is:

```text
nix run .#verify
```

Successful completion exits with status zero.  The source-reproduction stage
reports `trees_checked=3 passed=3`; the final line is
`MANIFEST.json ok (9511 modules)`.  The command also checks the canonical
residual-cover CSV digest
`62aa26c98deb98cb786fa1b21957b91ec16b1e2bd2a6319129c31449eb0effe3`.
This is a 9,511-module build and the first run downloads the pinned
Lean/mathlib cache.  Wall-clock and peak-memory numbers are not stated because
they vary with cache state and build parallelism.

That command includes the large certificate build. It is not invoked by this
paper's verifier.
