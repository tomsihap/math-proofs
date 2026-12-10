import OMAStatements.S_oeis_a088884
import Mathlib

-- OEIS A088884: the two conjectural comments of the entry.
-- Statement file: statements/oeis-a088884.lean of lefttosolve2/open-math-agents (module OMAStatements.S_oeis_a088884).
-- This proof follows proof.md of this folder: concatRev p is congruent to 2 * p modulo 3, and concatRev p >= 20.
-- How to check it: see the README.md of this folder.

open OMA.S_oeis_a088884

-- Lemma 1 of proof.md: a number and its digit sum agree modulo 3, so concatRev p = 2 * p modulo 3.
lemma concatRev_mod_three (p : ℕ) : concatRev p % 3 = 2 * p % 3 := by
  have hrev : Nat.ofDigits 10 (Nat.digits 10 p).reverse % 3 = p % 3 := by
    rw [Nat.ofDigits_mod, show 10 % 3 = 1 from rfl, Nat.ofDigits_one, List.sum_reverse]
    exact (Nat.modEq_three_digits_sum p).symm
  have hpow : 10 ^ (Nat.digits 10 p).length % 3 = 1 := by
    rw [Nat.pow_mod]
    norm_num
  have hmul : p * 10 ^ (Nat.digits 10 p).length % 3 = p % 3 := by
    rw [Nat.mul_mod, hpow]
    omega
  unfold concatRev
  omega

-- Lemma 2 of proof.md: for p >= 2 the concatenation is at least 10 * p >= 20.
lemma concatRev_ge (p : ℕ) (hp : 2 ≤ p) : 20 ≤ concatRev p := by
  have hne : Nat.digits 10 p ≠ [] := Nat.digits_ne_nil_iff_ne_zero.mpr (by omega)
  have hlen : 1 ≤ (Nat.digits 10 p).length := by
    rcases h : Nat.digits 10 p with _ | ⟨a, l⟩
    · exact absurd h hne
    · simp
  have hpow : 10 ≤ 10 ^ (Nat.digits 10 p).length := by
    calc 10 = 10 ^ 1 := by norm_num
      _ ≤ 10 ^ (Nat.digits 10 p).length := Nat.pow_le_pow_right (by norm_num) hlen
  have hmul : 2 * 10 ≤ p * 10 ^ (Nat.digits 10 p).length := Nat.mul_le_mul hp hpow
  unfold concatRev
  omega

-- A multiple of 3 that is at least 4 is not prime.
lemma not_prime_of_three_dvd (n : ℕ) (h : n % 3 = 0) (hn : 4 ≤ n) : ¬ n.Prime := by
  intro hp
  have h3 : 3 ∣ n := Nat.dvd_of_mod_eq_zero h
  have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp h3
  omega

theorem OMA.solution : type_of% @OMA.S_oeis_a088884.main := by
  refine ⟨?_, ?_⟩
  · -- Theorem 1 of proof.md
    intro p hp hc h3
    have hk := concatRev_mod_three p
    have hb := concatRev_ge p hp.two_le
    have hp0 : p % 3 ≠ 0 := by
      intro h
      exact h3 ((Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp (Nat.dvd_of_mod_eq_zero h)).symm
    have hp1 : p % 3 ≠ 1 := by
      intro h
      exact not_prime_of_three_dvd (concatRev p - 2) (by omega) (by omega) hc
    have hodd : p % 2 = 1 := by
      rcases hp.eq_two_or_odd with h | h
      · exfalso
        subst h
        have h22 : concatRev 2 = 22 := by norm_num [concatRev]
        rw [h22] at hc
        norm_num at hc
      · exact h
    omega
  · -- Theorem 2 of proof.md
    intro p hp
    have hk := concatRev_mod_three p
    have hb := concatRev_ge p hp.two_le
    have both : (concatRev p - 2).Prime → (concatRev p + 2).Prime → False := by
      intro hm hpl
      have hp1 : p % 3 ≠ 1 := fun h =>
        not_prime_of_three_dvd (concatRev p - 2) (by omega) (by omega) hm
      have hp2 : p % 3 ≠ 2 := fun h =>
        not_prime_of_three_dvd (concatRev p + 2) (by omega) (by omega) hpl
      have hp0 : p % 3 = 0 := by omega
      have hp3 : p = 3 :=
        ((Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp (Nat.dvd_of_mod_eq_zero hp0)).symm
      subst hp3
      have h33 : concatRev 3 = 33 := by norm_num [concatRev]
      rw [h33] at hpl
      norm_num at hpl
    exact ⟨fun hm hpl => both hm hpl, fun hpl hm => both hm hpl⟩
