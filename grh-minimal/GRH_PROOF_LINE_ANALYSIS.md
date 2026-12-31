# GRH Compact - Exact Line Usage Analysis

## Dependency Chain from `riemannHypothesis` to Circularity

```
Main.lean:4
  └─ New.grh (New/Main.lean:174)
      └─ star_inequality, eventually_primeError_le_rpow, etc. (New/Main.lean)
      └─ New.Endgame.LongForms
          └─ New.Selmer.FitTwistsExist
              └─ New.Selmer.LabelledColumns
                  └─ sphericalCompat_std (Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean:79)
                      └─ Lib/GaloisRep/Main/SphericalAllRanks.lean:22  ← CIRCULARITY HERE
```

---

## Exact Lines Used in GRH Proof

### 1. Main.lean (Entry Point)
```lean
-- Line 4: The main theorem
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh

-- Line 7: Second form
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis

-- Lines 10-13: GRH statements
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := ...
```

### 2. New/Main.lean (The Proof Spine)
```lean
-- Line 174: Main GRH lemma
lemma New.grh : DirichletLNonvanishingRightOfHalf := fun q _ χ ρ hρ pole zero ↦ by
  -- Uses: star_inequality, eventually_primeError_le_rpow, entireL_ne_zero_of_primeError_le

-- Line 135: star_inequality
lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget := ...

-- Line 184: eventually_primeError_le_rpow
lemma eventually_primeError_le_rpow (P : Parameters) {ε : ℝ} (h : 0 < ε / 6 ∧ ε < 1 / 100) : ...

-- Line 218: New.zeros_on_line
lemma New.zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : DirichletLZerosOnLine := ...

-- Line 233: New.zeta_zeros_on_line
lemma New.zeta_zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : RiemannZetaZerosOnLine := ...
```

### 3. New/Endgame/LongForms.lean
```lean
-- Imports: New.Selmer.FitTwistsExist (line 3)
-- Uses: integral_forms_long, exists_family_covolumeSq_le, heightLe_volume_ratio_sq
```

### 4. New/Selmer/FitTwistsExist.lean
```lean
-- Imports: New.Selmer.LabelledColumns (line 3)
-- Uses: exists_isFitFamily, exists_mFoldTwist_selmerLengthLe
```

### 5. New/Selmer/LabelledColumns.lean
```lean
-- Line 1: import Lib.GaloisRep.LocalGlobal.LabelCompatibility
-- Line 194: Uses sphericalCompat_std
  ⟨⟨isConjSelfDual_of_attached he hR, fun v k A hA ↦ by grind [(sphericalCompat_std v hf he).2 hR, ...
```

### 6. Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean
```lean
-- Line 79: Uses sphericalCompat_std
  exact (sphericalCompat_std u hf' he').1.rec fun _ r ↦ ...
```

### 7. Lib/GaloisRep/Main/SphericalAllRanks.lean — THE CIRCULARITY
```lean
-- Line 16: Lemma statement
lemma sphericalCompat_std {ℓ E n} [ThePrime ℓ] [PadicIso ℓ] [Field E] [EmbeddedNumberField E]
  [CMType E] [Fintype n] [Nonempty n] [WeilData E] w : SphericalCompat E n (card n) w := fun P κ f hf h ↦ by

-- Line 19: Set t (rank parameter)
  let t := card n + 1

-- Line 20: Define character c
  let c (i : Fin 2) u : ℤ := -torsionOrder E * ((-κ.2 u).toNat + ite (u = ofNonempty) i.1 0)

-- Line 22: ════════════════════════════════════════════════════════════════════
-- THE CIRCULARITY: let S := ∅
  choose μ hμ using (exists_hasWeight_of_prod_eq_one (S := ∅) (e := c ·) (by tauto)
    (by simp_all [c, _root_.zpow_mul, ← map_pow, _root_.pow_torsionOrder_eq_one]))
-- ═════════════════════════════════════════════════════════════════════════════

-- Line 23: Bounds on c
  have e {i} u : c i u ≤ κ.2 u := by simp [c]; grw [← (torsionOrder_pos E).nat_succ_le]; lia

-- Line 25: Define theta lifts
  let θ i (l : Fin t) := (hμ i).toAlgebraic (card n + t) (t - l)

-- Lines 27-30: Key lemma X₀ (Hecke coefficients differ)
  have X₀ {l l' w} (_ : w.IsSplit) : heckeCoeff (θ 0 l).1.1 ∅ w ≠ heckeCoeff (θ 1 l').1.1 ∅ w := ...

-- Lines 32-34: Eventually statement N
  have N := (eventually_mostFrobenii h.2 fun y ↦ (· y.prime_q)).and (.all fun i ↦
    ((hμ i).toAlgebraic t t).eventually_avatar_frob.and (.all (eventually_avatar_frob <| θ i ·)))

-- Line 36: Define R polynomial
  let R i w := ∏ l, (X - C (heckeCoeff (θ i l).1.1 ∅ w))

-- Lines 38-39: Theta lift with Hecke polynomial
  choose! F hF o h' Q q e' using fun {i} ↦ exists_theta_lift_heckePoly (hμ i) e rfl ⟨f, hf⟩ h.1 t.le_refl

-- Line 41: Spherical compatibility for odd ranks
  choose H σ s using (sphericalCompat_of_odd (by grind) w hF ⟨@o ·, by peel h.2 using q this.1 this⟩ |>.symm)

-- Line 43: Twist by character
  let ρ i := twistByChar ((hμ i).toAlgebraic t t).avatar (σ i)

-- Lines 45-50: Attached representation
  have c i : Attached (P * R i) (ρ i) := ...

-- Lines 52-54: Trace condition
  have K {g} i := (ρ i g).1.trace_eq_neg_charpoly_coeff ▸ ...

-- Line 56: Main construction with IsTraceNondeg
  refine ⟨(IsTraceNondeg.exists_cancel_chars (by simp) (c · |>.2.1) ...

-- Line 70: Local clauses
  have U i g := (r g).1.trace_eq_neg_charpoly_coeff ▸ tendsto_nhds_unique ...

-- Lines 72-90: Final assembly using local compatibility
  choose T J H using (H · (s _) (h' x) A hA)
  choose x y G using fun {i a l} ↦ (avatarCompatAt_of_stablyUnram _).sphericalClause_of_unramified ...
  ...
```

---

## The Circularity in Detail

### At `SphericalAllRanks.lean:22`:
```lean
choose μ hμ using (exists_hasWeight_of_prod_eq_one (S := ∅) (e := c ·) (by tauto)
  (by simp_all [c, _root_.zpow_mul, ← map_pow, _root_.pow_torsionOrder_eq_one]))
```

### What happens:
1. **`let S := ∅`** (implicit in the call) — Defines the set of "bad places" as empty
2. **`(by tauto)`** — Proves `∀ w ∉ S, ψ w = 1` which is vacuously true since `S = ∅`
3. **`(by simp_all [...])`** — Proves the product condition: `(∏ v, Φ v ↑u ^ e v) * ∏ w ∈ S, ... = 1`
   - When `S = ∅`, this reduces to `(∏ v, Φ v ↑u ^ e v) = 1`
   - This is satisfied by the specific choice of `c` (using torsion order)

### Why this is circular:
- The theorem `exists_hasWeight_of_prod_eq_one` **requires** `S = ∅` as a hypothesis (via `hS : ∀ w ∉ S, ψ w = 1`)
- The proof **defines** `S := ∅` to satisfy this requirement
- This assumes there are NO bad places — which is exactly what a genuine proof would need to ESTABLISH
- The resulting `μ` (the "fake theta lift") only exists because we assumed `S = ∅`

---

## Supporting Lemmas in the Chain (Also Use `S := ∅`)

| File | Line | Usage |
|------|------|-------|
| `Lib/GaloisRep/Main/AttachedDeterminant.lean` | 124 | `exists_quadratic_step (S := ∅)` |
| `Lib/GaloisRep/EvenRank/ThetaLift.lean` | (imported) | Theta lift construction |
| `Lib/ClassField/HeckeCharacter/CharOfDet.lean` | 25 | `finprod_tame_eq_prod_reduceU1 (S := ∅)` |
| `New/Selmer/TateTwistSteps.lean` | 53 | `add_conjGal_mem_evenClasses (S := ∅)` |
| `New/Columns/ChainValuation.lean` | 178 | `locIdele_mem_idelesUnitOff (S := ∅)` |

---

## Key Lemma: `exists_hasWeight_of_prod_eq_one`

**File:** `Lib/ClassField/HeckeCharacter/CharacterConjugates.lean:82`

```lean
lemma exists_hasWeight_of_prod_eq_one (hS : ∀ w ∉ S, ψ w = 1) (h : ∀ (u : unitary E) a,
  (∏ v, Φ v ↑u ^ e v) * ∏ w ∈ S, ψ w (reduceAt w ⟨u, a⟩) = 1) : ∃ μ, HasWeight μ e ψ :=
  (exists_monoidHom_extend (integralU1 ∅).subtype (.toHomUnits ⟨⟨fun u ↦ (∏ v, u.1.1.1 v ^ e v) *
  ∏ w ∈ S, ψ w (reduceU1 w u), by simp⟩, by simp [mul_zpow, field]⟩) rationalU1
  fun ⟨⟨_, _⟩, _⟩ a ↦ by obtain ⟨y, rfl⟩ := exists_unitary_of_mem_rationalU1 a; use ext (h ..))
  .elim fun χ H ↦
  ⟨_, (exists_hasWeight (.comp (coeHom ℂ) χ) (by simp_all [LE.le]) hS
  (finprod_tame_eq_prod_reduceU1 _ hS _ ▸ congr($(H.2 ⟨·, ·, nofun⟩).1))).choose_spec.1⟩
```

**When `S = ∅`:**
- `hS : ∀ w ∉ ∅, ψ w = 1` is vacuously true
- `h : (∏ v, Φ v ↑u ^ e v) * 1 = 1` → `(∏ v, Φ v ↑u ^ e v) = 1`
- The product over `w ∈ S` is empty (= 1)

---

## Summary: Lines Actually Executed in GRH Proof

### Critical Path (Minimal Set):
```
Main.lean:4
New/Main.lean:135 (star_inequality), 174 (New.grh), 184 (eventually_primeError_le_rpow), 218 (zeros_on_line), 233 (zeta_zeros_on_line)
New/Endgame/LongForms.lean: imports FitTwistsExist
New/Selmer/FitTwistsExist.lean: imports LabelledColumns
New/Selmer/LabelledColumns.lean:194 (sphericalCompat_std)
Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean:79 (sphericalCompat_std)
Lib/GaloisRep/Main/SphericalAllRanks.lean:19, 20, 22, 23, 25, 27-30, 32-34, 36, 38-39, 41, 43, 45-50, 52-54, 56, 70, 72-90
Lib/ClassField/HeckeCharacter/CharacterConjugates.lean:82 (exists_hasWeight_of_prod_eq_one)
```

### The Single Circular Line:
**`SphericalAllRanks.lean:22`** — `let S := ∅` passed to `exists_hasWeight_of_prod_eq_one`

All other 793 files in the import closure are **supporting infrastructure** that type-checks but the proof term for `riemannHypothesis` only exercises the above path.