# Hexagon (`hexagonmath.org`) Submission Package

Upload file: `hexagon/Hexagon_Cheeger_Distortion_Source.zip`
- Format: **pdfLaTeX source only** (`main.tex`, pure ASCII, verified 3-pass `pdflatex` with 0 errors, 0 warnings, and 0 overfull hboxes; no code files included, per Hexagon policy).
- Author in `main.tex`: `Tuomas Peronvuo (Independent Researcher)`
- AI-Assistance Disclosure: Included at the bottom of the manuscript (end of Section 7, immediately before References).
- SHA-256: `69b7102ed729f14356f4c7d7242b2dab000a47b346cbfcf9cbfd746bfb37f9ca`

---

## 1. Title
```text
The Exponential Rate of Cheeger Distortion Under Abelianization: Weighted Finite Nilpotent Groups and a Reduction to Metabelian Quotients
```

## 2. Contributor
- **Name:** `Tuomas Peronvuo`
- **Affiliation:** `Independent Researcher`
- Link your ORCID iD in the Hexagon submission form.

## 3. Abstract
```text
The ratio h_A / h_G of the Cheeger constant of a finite nilpotent walk's abelianization A = G/G' to that of the original walk on G can grow exponentially in the nilpotency class L. Let R_L denote the supremum of h_A / h_G over all nontrivial finite nilpotent groups of class at most L and all generating probability laws mu on G, with no restriction on degree, rank, symmetry, or minimum generator weight. We determine the exact exponential rate of R_L: 2^{L-1} <= R_L^{met} <= R_L <= C(1 + L) 2^L, so lim_{L -> infinity} R_L^{1/L} = 2, where R_L^{met} restricts to metabelian nilpotent groups (G'' = 1). This sharply separates worst-case Cheeger distortion (2^L) from worst-case relaxation-time distortion (4^L, attained on dihedral 2-groups).

The proof establishes a stronger structural reduction to the maximal metabelian quotient M = G/G'': 0 <= h_A / h_G - h_A / h_M <= 12288 * 2^L, and ||f - P_M f||_2^2 <= (6144 * 2^L / h_A) E_G(f). In particular, the entire spectral subspace of the symmetrized Laplacian below h_A / (6144 * 2^L) factors through M, and R_L = O(2^L) holds if and only if R_L^{met} = O(2^L). Outside M, simultaneous subword control over all conjugates exploits 2c + t + b <= L to neutralize the quadratic cost of commutator word length. Within M, a commutator Z = [X, Y] of two independent lazy walks of length N = ceil(1/h_A) detects every nontrivial alternating bicharacter uniformly, yielding an indicator-L^1 estimate within a linear factor 1 + L of the dihedral lower bound. When the abelianization A has exponent two, summing disjoint-arc bounds across character orders via the order-depth inequality D + e - 1 <= L and binary polynomial support bounds removes the linear factor completely, giving h_A / h_G = O(2^L). All arguments are unconditional.
```

## 4. Subject Classification
- **Primary Subject:** `math.GR` — Group Theory
- **Secondary Subjects:** `math.PR` — Probability; `math.CO` — Combinatorics

## 5. Tags / Keywords & MSC 2020
- **Tags:** `nilpotent groups`, `metabelian groups`, `Cheeger constant`, `conductance`, `abelianization`, `Cayley graphs`, `spectral gap`, `AI-assisted mathematics`, `MSC 20D15`, `MSC 05C48`, `MSC 60B15`, `MSC 60J27`, `MSC 20F18`

## 6. License
- **Recommended:** `CC BY 4.0` (or `hexagonmath.org perpetual, non-exclusive license 1.0`)

## 7. AI-Use Disclosure (Hexagon Form)
- **Text origin:** Select the option reflecting your workflow (`Primarily AI-generated` or `Mixed human and AI`).
- **Human understanding:** Select the option reflecting your personal review (`Fully checked and understood`, `Some parts checked and understood`, or `Not checked by a human`).
- **Declared AI tools:** List the models used (e.g., `OpenAI Codex / GPT`, `Google Gemini`).
- **Supplementary disclosure / comments (paste into Hexagon form; add your GitHub URL):**
```text
Proof exploration, drafting, multi-role internal mathematical auditing, and LaTeX typesetting were conducted with AI assistance (large language models). All theorems and proofs are unconditional and do not rely on computation. The companion standalone exact-arithmetic verification suite and byte-reproducible replay archive (SHA-256: 55776ef1304e3733808d248ab4b3cedafdc1e4242715a2efb994341c0f86f625) are hosted on GitHub at: <YOUR_GITHUB_REPO_URL>. Independent external peer review is welcome.
```
