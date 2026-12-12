# 2D Lattice Yang–Mills–Higgs: Higgs Screening vs. Center-Symmetry Freezing

**Title:** *Higgs Screening Versus Center-Symmetry Freezing in 2D Lattice Yang--Mills--Higgs Theory: Exact Unitary-Gauge Equivalence, Fradkin--Shenker $O(1/\kappa)$ Spectral-Gap Collapse, and Exponential Charge-$q$ / Adjoint-Higgs Slowing Down*  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**License:** Manuscript (`paper/`) CC-BY-4.0; Lean 4.36.0 proofs & Python verification suite (`lean/`, `scripts/`, `tests/`) MIT.

## Main Results

1. **Exact Unitary-Gauge Isometric Equivalence (Theorem 1.1):** Universal two-sided bounds between gauge-invariant functional inequalities on $(G^{|E|} \times G^{|V|})$ and unitary-gauge edge measures: $\frac{1}{9} \le C^{\mathrm{inv}}/C^{\mathrm{UG}} \le 1$ for general fundamental Higgs ($G \subset \mathrm{U}(d)$ on $\Lambda_L, \mathbb{T}_L^2$, and $\frac{1}{1+2\Delta}$ on general graphs), $\frac{1}{1+8/q^2} \le C^{\mathrm{inv}}/C^{\mathbb{Z}_q\text{-}\mathrm{inv}} \le 1$ for charge-$q$ Abelian Higgs ($q \ge 1$), and $\frac{1}{3} \le C^{\mathrm{inv}}/C^{\mathbb{Z}_2\text{-}\mathrm{inv}} \le 1$ for adjoint $\mathrm{SO}(3)$-valued $\mathrm{SU}(2)$ Higgs.
2. **Asymptotically Exact Supersolution Spectral Gaps & Fradkin--Shenker $O(1/\kappa)$ Collapse (Theorem 1.2):** Exact supersymmetric isospectrality on $\mathrm{U}(1)$ ($\mathrm{Spec}_{\mathrm{even}}\setminus\{0\} = \mathrm{Spec}_{\mathrm{odd}}$) + three explicit polynomial sum-of-squares supersolutions proving $\lambda_1(w_\alpha^{\mathrm{U}(1)}) \ge \alpha - \frac{5}{3}$ and $\lambda_1(w_\alpha^{\mathrm{SU}(2)}) \ge \alpha - \frac{1}{2}$, paired with a self-contained finite-partial-sum Gauss--Seidel contraction theorem proving $C_{\mathrm{P}}^{\mathrm{inv}} \le \frac{8}{\kappa}$ uniformly across all $L$ and arbitrarily large $|\beta|$ inside the Fradkin--Shenker Higgs cone ($\kappa \ge \max(6, 14|\beta| + 2)$ for $\mathrm{U}(1)$ and $\kappa \ge 14|\beta| + 2$ for $\mathrm{SU}(2)$), plus a $\kappa$-uniform and $L$-uniform $O(1)$ LSI on the strong-coupling strip $|\beta| < c_0$.
3. **Exponential Center-Symmetry Freezing for Charge-$q$ Abelian Higgs ($q \ge 2$, Theorem 1.3):** Exact unit-modulus $\mathbb{Z}_q$-equivariant harmonic phase $\Psi_{\kappa,q}(\theta) = \exp(i\,I_0(\kappa)^{-1}\int_0^\theta e^{-\kappa\cos(qs)}\mathrm{d}s)$ and one-line Jensen $\mathbb{Z}_q$-orbit bound proving $C_{\mathrm{LS}}^{\mathrm{inv}} \ge C_{\mathrm{P}}^{\mathrm{inv}} \ge \frac{I_0(\kappa)^2 e^{-2|\beta|}}{(1+8/q^2)L}$ on $\mathbb{T}_L^2$ and $\inf_L C_{\mathrm{LS}}^{\mathrm{inv}} \ge \frac{I_0(\kappa)^2 e^{-2(1+m)|\beta|}}{4(1+8/q^2)}$ on both $\Lambda_L$ ($m=1$) and $\mathbb{T}_L^2$ ($m=2$).
4. **Non-Abelian Fundamental-vs.-Adjoint $\mathrm{SU}(2)$ Dichotomy (Theorem 1.4):** Real-analytic center-odd observable $\Psi_\kappa(V) = \mathrm{erf}(\sqrt{\kappa}\mathrm{Tr}(V))/\mathrm{erf}(2\sqrt{\kappa})$ proving exponential slowing down along $\mathbb{T}_L^2$ Polyakov loops ($\ge \frac{1}{192 L}\kappa^{-2}e^{4\kappa - 4|\beta|}$) and uniformly in all volumes $L \to \infty$ ($\ge \frac{1}{768\cosh^2(2m|\beta|)}\kappa^{-2}e^{4\kappa - 4|\beta|}$ for $\kappa \ge 8|\beta| + 6$).

## Verification Summary

| Layer | Artifact | Verified Status |
|---|---|---|
| Pure-`Init` Lean 4.36.0 | `lean/YM2DHiggsScreeningFreezing.lean`, `lean/AuditAxioms.lean` | **30/30 theorems**, `-DwarningAsError=true`, `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool` |
| 50-Digit `mpmath.iv` + `Fraction` | `scripts/verify_zero_float.py`, `certificates/report.json` | **654/654 checks** (`585` exact + `20` analytic all-coupling + `18` diagnostic + `31` Lean/AST), `AST_AUDIT = [0, 0, 0]`, `PASS_INTERVAL_AND_EXACT_Q` |
| Test Suite | `tests/test_certificates.py` | **7/7 `pytest -v -W error` PASSED** |

## Reproducing Locally

```bash
cd lean && lake build && lake env lean AuditAxioms.lean > /tmp/audit.txt && diff -u audit_axioms_output.txt /tmp/audit.txt
cd .. && python3 scripts/verify_zero_float.py && pytest -v -W error
```
