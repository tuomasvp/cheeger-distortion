# The Exponential Rate of Cheeger Distortion Under Abelianization

**Weighted Finite Nilpotent Groups and a Reduction to Metabelian Quotients**

**Author:** Tuomas Peronvuo (Independent Researcher)

This repository contains the publication-ready LaTeX manuscript, compiled PDF, audited Markdown draft, and byte-reproducible exact-arithmetic verification suite proving that the worst-case exponential rate of Cheeger distortion under abelianization across all finite nilpotent groups of class at most $L$ and all generating probability laws is exactly $2$.

---

## Main Results

Let $G$ range over all nontrivial finite nilpotent groups of nilpotency class at most $L$, and let $\mu$ range over all generating probability distributions on $G$. Write $A = G/G'$ for the abelianization, $M = G/G''$ for the maximal metabelian quotient, and $R_L = \sup_{G, \mu} h_A / h_G$, $R_L^{\mathrm{met}} = \sup_{G, \mu : G'' = 1} h_A / h_G$.

* **Theorem 1.1 (Exact Exponential Rate):** There is an absolute constant $C > 0$ (explicitly $C = 2^{74}$) such that
  $$2^{L - 1} \le R_L^{\mathrm{met}} \le R_L \le C(1 + L) 2^L, \qquad \lim_{L \to \infty} R_L^{1/L} = 2.$$
* **Theorem 1.2 (Metabelian Reduction):** For every finite nilpotent group of class at most $L$ and every generating law $\mu$,
  $$0 \le \frac{h_A}{h_G} - \frac{h_A}{h_M} \le 12288 \cdot 2^L, \qquad \|f - P_M f\|_2^2 \le \frac{6144 \cdot 2^L}{h_A}\mathcal{E}_G(f).$$
  Thus the entire spectral subspace below $h_A / (6144 \cdot 2^L)$ factors through $M$, and $R_L = O(2^L)$ holds if and only if $R_L^{\mathrm{met}} = O(2^L)$.
* **Theorem 1.3 (Binary Abelianizations):** Whenever $A = G/G'$ has exponent $2$, $h_A / h_G \le 2^{60} 2^L$ with no rank, support, or weight restriction (sharp in order via dihedral $2$-groups $D_{2^{L+1}}$).

---

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── CITATION.cff
├── HEXAGON_SUBMISSION.md
├── SHA256SUMS.release
├── paper/
│   ├── The_Exponential_Rate_of_Cheeger_Distortion_Under_Abelianization.pdf  (12-page compiled PDF)
│   └── Cheeger_Distortion_Abelianization.tex                                (standalone pdfLaTeX source)
├── hexagon/
│   └── Hexagon_Cheeger_Distortion_Source.zip                                (pdfLaTeX-only upload for hexagonmath.org)
├── archive/
│   └── Cheeger_Distortion_Replay.zip                                        (byte-reproducible replay archive)
└── replay/
    ├── Cheeger_Distortion.md                                                (audited Markdown draft)
    ├── verify.py                                                            (exact integer/rational/cycle checks)
    ├── replay.py                                                            (SHA-256 + isolated replay runner)
    ├── package.py                                                           (deterministic archive rebuilder)
    ├── exact.txt                                                            (archived expected output)
    ├── README.md                                                            (replay documentation)
    └── SHA256SUMS                                                           (payload manifest for replay/)
```

---

## Quick Verification

```bash
python3 -I replay/replay.py
```

To recompile the PDF from LaTeX source:

```bash
pdflatex -interaction=nonstopmode paper/Cheeger_Distortion_Abelianization.tex
pdflatex -interaction=nonstopmode paper/Cheeger_Distortion_Abelianization.tex
```

---

## Checksums (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `paper/The_Exponential_Rate_of_Cheeger_Distortion_Under_Abelianization.pdf` | `42b1ba512c1918aea08f37dee3cdc68fc24f628a468279d34464ed2c7c519f01` |
| `paper/Cheeger_Distortion_Abelianization.tex` | `f85ec1aba5cb8e8ac1d5985b75219d07ca19f33ca37b716e0c6597ef9dcb1400` |
| `hexagon/Hexagon_Cheeger_Distortion_Source.zip` | `69b7102ed729f14356f4c7d7242b2dab000a47b346cbfcf9cbfd746bfb37f9ca` |
| `archive/Cheeger_Distortion_Replay.zip` | `55776ef1304e3733808d248ab4b3cedafdc1e4242715a2efb994341c0f86f625` |

---

## Citation

```bibtex
@misc{peronvuo2026cheegerdistortion,
  title  = {The Exponential Rate of Cheeger Distortion Under Abelianization: Weighted Finite Nilpotent Groups and a Reduction to Metabelian Quotients},
  author = {Peronvuo, Tuomas},
  year   = {2026},
  month  = dec,
  note   = {Independent Researcher; preprint and exact-arithmetic verification archive available on GitHub and Hexagon}
}
```

---

## AI-Assistance Disclosure

Proof exploration, manuscript drafting, multi-role internal mathematical auditing, and LaTeX typesetting were conducted with AI assistance (large language models). All theorems and proofs are unconditional and do not rely on computation; the standalone exact-arithmetic verification suite is provided solely as an independent sanity check on finite identities and examples. Independent human peer review and formal historical priority remain unestablished.
