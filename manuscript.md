---
title: "A Unit-Nuclear-Charge Counterexample to the Müller Energy Lower-Bound Conjecture"
subtitle: "A three-electron existence proof with physical spin"
author: "Xiuzhi Yang"
date: "December 5, 2026"
geometry: margin=1in
fontsize: 11pt
---

**Main theorem.** There exist a finite integer \(K>3\) and pairwise distinct positions \(R_1,\ldots,R_K\in\mathbb R^3\) such that

\[
V(x)=\sum_{j=1}^K\frac1{|x-R_j|},
\qquad
E_{\mathrm M}(3,2;V)>E_{\mathrm Q}(3,2;V).
\tag{T}
\]

Every nuclear charge is exactly one. Both quantities are the full continuum energy infima at the same fixed nuclei, electron number, and physical spin multiplicity. The Müller functional is the original unshifted functional. The same strict ordering holds if nucleus–nucleus repulsion is included, because it is the same finite additive constant in both models. The positions can additionally be chosen rational, by the continuity argument in Part VI.

This strengthens the earlier positive-real-charge construction by removing its nonintegral-charge limitation. The conclusion is an analytic existence counterexample, obtained by an ordered selection of finite parameters. It does not specify a numerical list of all nuclear coordinates, impose neutrality, or give a one-nucleus counterexample.

**Proof status.** This manuscript contains the analytic argument developed in the present work. Its exact algebra and cubature identities are checked by the accompanying program, which passed 52 checks. That computation does not constitute formal verification of the analytic proof, and no external peer-review or publication status is claimed for this manuscript. The literature and GitHub source audit is separated from the proof in Appendix B.

**Adversarial revision.** A fresh audit on 2026-12-05 independently reconstructed the finite mechanism, the geometric and nonlinear variational reduction, and the full-domain unit-nucleus limit. The separate finite checker passed 46 exact identities and numerical diagnostics in the full 220-dimensional three-electron space. The audit led to explicit clarifications of complex gradient directions, the Sobolev limit at a collapsing neck, weighted resolvent bounds, regular surface charts, cross-patch node separation, and trace preservation. These checks support the argument but are not external peer review or proof-assistant verification. The fixed-nucleus conclusion does not assert an energy ordering after independently minimizing both models over nuclear positions.

## 0. Definitions and organization

Let

\[
\mathfrak H=L^2(\mathbb R^3;\mathbb C^2),
\qquad
\mathcal A_N=\{\gamma:0\le\gamma\le1,\ 
\operatorname{Tr}\gamma=N,\ T(\gamma)<\infty\},
\]

\[
T(\gamma)=\frac12\operatorname{Tr}(-\Delta\gamma),
\qquad
\rho_\gamma(x)=\sum_{\sigma=1}^2\gamma(x,\sigma;x,\sigma),
\]

\[
D(\rho)=\frac12\iint\frac{\rho(x)\rho(y)}{|x-y|}\,dx\,dy,
\qquad
X(S)=\frac12\sum_{\sigma,\tau=1}^2
\iint\frac{|S(x,\sigma;y,\tau)|^2}{|x-y|}\,dx\,dy.
\]

We use a positive attraction amplitude \(V\), so the one-particle operator is \(-\Delta/2-V\). The two infima are

\[
E_{\mathrm M}(N,2;V)
=\inf_{\gamma\in\mathcal A_N}
\left\{T(\gamma)-\int V\rho_\gamma
+D(\rho_\gamma)-X(\sqrt\gamma)\right\},
\]

\[
E_{\mathrm Q}(N,2;V)
=\inf_{\substack{\Psi\in\wedge^N\mathfrak H\\\|\Psi\|_2=1}}
\left\langle\Psi,
\left[\sum_{i=1}^N\left(-\frac12\Delta_i-V(x_i)\right)
+\sum_{i<j}\frac1{|x_i-x_j|}\right]\Psi\right\rangle.
\]

All unbounded-operator traces and expectations mean quadratic-form traces and expectations. The same definitions on a bounded domain use Dirichlet boundary conditions; functions and kernels are extended by zero in Coulomb integrals. The arguments below that use a general finite spin multiplicity apply, in particular, to the physical value two.

Part I constructs a strict finite-dimensional gap and realizes its kinetic matrix and Coulomb coefficients by three thin Dirichlet dumbbells. Part II proves a nonlinear spectral-truncation estimate for the entire Müller admissible class. Part III passes to one fixed smooth Dirichlet region while retaining a strict gap. Part IV constructs unit-charge nuclei approximating its capacitary potential in the full form domain. Part V proves convergence of both complete energy infima even though the total nuclear charge grows. Part VI selects one finite configuration and proves the optional rational-position strengthening.

The external analytic inputs are classical: Wigner–Yanase convexity, Dirichlet min–max and compactness, bounded resolvent calculus, Sobolev and Hardy inequalities, Hardy–Littlewood–Sobolev, Hoffmann–Ostenhof, Powers–Størmer, smooth triangulation, and Newtonian capacity. The problem-specific estimates, including the full-domain unit-charge replacement, are proved below. No recent AI-associated theorem is a premise.

### Ordered parameter choices

1. Fix the two planar densities in Part I and their Coulomb constants \(U,V\). Their difference satisfies \(\kappa=U-V>11/30\). The exact finite witness has advantage greater than \(\kappa/60\) over the global finite Müller minimum.

2. Fix, once and for all,

   \[
   \varepsilon=10^{-5},\qquad w=10^{-6}.
   \]

   Part I proves a maximum Coulomb coefficient error less than \(297/10^6\). After all finite-model errors, the gap remains greater than \(1/300\). The large transverse kinetic constant is now fixed.

3. Let the neck parameter \(r\) tend to zero, with this microgeometry fixed. If \(2\theta_r>0\) is the even/odd splitting of one symmetric dumbbell, choose

   \[
   a_r=\frac{\theta_r}{\kappa\tau_*},
   \qquad
   \mu_r=\frac{a_r\kappa d_*}{\pi^2}.
   \]

   The deformed low matrix is \(a_rh_*+o(a_r)\), after a common scalar shift. The high-band gap and kinetic comparison are uniform in this limit.

4. Part II bounds the error between the unrestricted Müller infimum and its low-band value by \(O(a_r^{5/4})\). Choose one sufficiently small positive \(r\) so that the full weak-coupling Dirichlet gap exceeds \(a_r/600\).

5. Scale that domain by \(a_r\). This gives a fixed bounded Lipschitz region \(\Omega\), with connected exterior, and ordinary unit-strength Coulomb interaction. Its Dirichlet gap exceeds \(1/(600a_r)\).

6. Use Part III to select one fixed smooth inner region \(G\), with connected exterior and a strict Dirichlet gap. No smooth-domain limit remains after this choice.

7. Let \(u\) be the capacitary potential of this fixed region. Part IV constructs a sequence \(M_k\to\infty\) and finite unit-nucleus potentials \(V_k\). Simultaneous approximation quantizes the finitely many patch masses with absolute error tending to zero. Degree-three-exact, four-node Gauss cubature gives the full form estimate

   \[
   \left|\int(V_k-M_ku)|f|^2\right|
   \le\epsilon_k q_{M_k}[f]+\zeta_k\|f\|_2^2,
   \qquad \epsilon_k,\zeta_k\to0.
   \]

8. Part V proves that both shifted infima converge to their Dirichlet values. Select one sufficiently large finite \(k\) to preserve the strict gap. The common scalar \(3M_k\) cancels. This selected potential already has only unit charges and finitely many distinct nuclei.

Every limiting construction is used to select a finite final object. No hard wall, auxiliary spin multiplicity, altered interaction strength, or nonlocal one-particle operator occurs in the final Hamiltonian.

---

# Part I. The finite model and its Dirichlet realization


## 1. Exact effective model with physical spin

There are two sites, labelled \(A,B\), and three spatial labels at each site. With the physical two-dimensional spin space, the one-particle space is

\[
\mathfrak h=\mathbb C^2\otimes\mathbb C^6.
\]

The first factor indexes the two sites; the second consists of three spatial labels and two spin states. Coulomb matrix coefficients depend only on the site:

\[
J_{AA}=J_{BB}=U,\qquad J_{AB}=J_{BA}=V,\qquad
\kappa=U-V>0.
\]

This is the ideal limit of disjoint spatial orbitals with nearly equal Coulomb charge profiles, not a replacement of the spin multiplicity by six.

For any \(0\le\gamma\le1\), \(\operatorname{Tr}\gamma=3\), write

\[
S=\sqrt\gamma,\quad n_A=\operatorname{Tr}\gamma_{AA},\quad
n_B=\operatorname{Tr}\gamma_{BB},\quad Q(\gamma)=\|S_{AB}\|_{\mathrm{HS}}^2.
\]

Then

\[
D(\rho_\gamma)=\frac U2(n_A^2+n_B^2)+Vn_An_B,
\]

\[
X(\sqrt\gamma)=\frac U2\operatorname{Tr}\gamma-\kappa Q(\gamma),
\]

and hence

\[
W_{\mathrm M}(\gamma)=3U-\kappa n_An_B+\kappa Q(\gamma).
\tag{I.1}
\]

At fixed trace, this is a convex functional. Indeed, \(-n_An_B\) is a convex quadratic in \(n_A-n_B\), and \(Q\) is the Wigner–Yanase skew information for the site projection [WY, S]. Equivalently, this is the standard Müller convexity theorem specialized to this kernel.

Set

\[
p=\frac{37}{55},\qquad b=\frac{18}{55},\qquad t=\frac{16}{55},
\qquad R=\begin{pmatrix}p&t\\t&b\end{pmatrix},
\]

\[
s=\sqrt{pb-t^2}=\frac{\sqrt{410}}{55},\qquad d_R=1+2s,
\qquad f_R=\frac{t^2}{d_R}.
\]

The candidate density matrix is the strict interior point

\[
\gamma_* =\frac12 R\otimes I_6.
\tag{I.2}
\]

It has trace three and all eigenvalues strictly between zero and one. Define

\[
d_* =\frac{p-b}{2}\left(3+\frac{t^2}{s d_R^2}\right),
\qquad
\tau_* =\frac{t}{d_R}+\frac{t^3}{s d_R^2}.
\tag{I.3}
\]

Both constants are positive. Numerically,

\[
d_*\simeq0.5313520364376707,\qquad
\tau_*\simeq0.1897261022405054.
\]

Take the spin- and label-independent one-particle matrix

\[
h_* =\kappa
\begin{pmatrix}-d_*&-\tau_*\\-\tau_*&d_*\end{pmatrix}\otimes I_6.
\tag{I.4}
\]

### Global Müller minimization, including all twelve one-particle dimensions

For a general real symmetric positive matrix \(R'=(r_{ij})\),

\[
|(\sqrt{R'})_{12}|^2
=\frac{r_{12}^2}{r_{11}+r_{22}+2\sqrt{r_{11}r_{22}-r_{12}^2}}.
\]

At \(R\), the off-diagonal entry of its matrix gradient is \(\tau_*\), and the difference of the diagonal entries is

\[
\frac{t^2(p-b)}{s d_R^2}.
\]

The direct term contributes the additional diagonal difference \(3\kappa(p-b)\). Thus

\[
h_*+\nabla W_{\mathrm M}(\gamma_*)=\lambda I_{12}
\]

for some real scalar \(\lambda\). To justify that this is the full gradient, rather than only the gradient on a symmetric subspace, observe that both \(W_{\mathrm M}\) and \(\gamma_*\) are invariant under simultaneous arbitrary \(U(6)\) rotations of the label-spin factors at the two sites. The full gradient therefore has the form of a two-by-two matrix tensor \(I_6\); complex conjugation invariance at this real matrix also forces its two-by-two gradient to be real. Real symmetric variations therefore determine it completely. Appendix A independently derives the full Hermitian gradient through its Sylvester equation, including the imaginary and cross-label directions.

Convexity now gives, for every admissible twelve-dimensional density matrix,

\[
\operatorname{Tr}(h_*\gamma)+W_{\mathrm M}(\gamma)
\ge\operatorname{Tr}(h_*\gamma_*)+W_{\mathrm M}(\gamma_*).
\tag{I.5}
\]

Thus this is a global Müller minimum with physical spin and no imposed label or spin symmetry.

### A strict exact quantum advantage

The coefficient witness below is taken from Seiringer [S]. Use one up-spin electron of each of the three spatial labels. To fix all fermionic signs, define the state with creation operators in increasing label order:

\[
\Psi_*=
\sum_{\varepsilon\in\{A,B\}^3}c_\varepsilon
a^\dagger_{\varepsilon_1,1,\uparrow}
a^\dagger_{\varepsilon_2,2,\uparrow}
a^\dagger_{\varepsilon_3,3,\uparrow}|0\rangle.
\]

Assign the coefficient \(2/\sqrt{55}\) when all three entries are \(A\); assign \(4/\sqrt{55}\) to each configuration with two entries equal to \(A\); assign \(1/\sqrt{55}\) to each configuration with one entry equal to \(A\); and assign zero to the remaining configuration. This defines a normalized fermionic state. Its spatial one-particle density matrix in the up-spin sector is \(R\otimes I_3\), with the positive off-diagonal entry \(t\) specified above. Using a different ordering of the underlying one-particle basis requires the corresponding fermionic signs in the coefficients; the displayed creation-operator order removes that convention ambiguity.

The one-particle energy in \(\Psi_*\) equals that of \(\gamma_*\). For the exact interaction,

\[
\langle W\rangle_{\Psi_*}=3U-\frac{102}{55}\kappa.
\]

At \(\gamma_*\), \(n_A=3p\), \(n_B=3b\), and \(Q=3f_R\). Hence

\[
\langle W\rangle_{\Psi_*}-W_{\mathrm M}(\gamma_*)
=\delta\kappa,
\]

\[
\delta=\frac{384}{3025}-\frac{768}{55(55+2\sqrt{410})}
<-\frac1{60}.
\tag{I.6}
\]

Combining (I.5) and (I.6),

\[
E_{\mathrm Q}^{\mathrm{eff}}\le
\langle\Psi_*,H_*\Psi_*\rangle
=E_{\mathrm M}^{\mathrm{eff}}+\delta\kappa
<E_{\mathrm M}^{\mathrm{eff}}-\frac{\kappa}{60}.
\tag{I.7}
\]

This strict gap is obtained without determining the exact quantum minimizer.

## 2. Three thin spatial layers produce the ideal Coulomb coefficients

Let

\[
\rho_A(x_1,x_2)=4\sin^2(\pi x_1)\sin^2(\pi x_2)
\mathbf1_{(0,1)^2}(x_1,x_2),
\qquad \rho_B(x)=\rho_A(x-(4,0)).
\]

They are probability densities on a two-dimensional plane. Define finite Coulomb numbers

\[
J_{ab}=\iint_{\mathbb R^2\times\mathbb R^2}
\frac{\rho_a(x)\rho_b(y)}{|x-y|}\,dx\,dy.
\tag{I.8}
\]

Finiteness follows because \(1/|x-y|\) is locally integrable in two dimensions and the densities are bounded with compact support. Translation symmetry gives \(J_{AA}=J_{BB}=U\), and the positive Coulomb quadratic form gives \(U-J_{AB}>0\). More explicitly,

\[
U\ge\frac1{\sqrt2},\qquad V=J_{AB}\le\frac13,
\qquad\kappa\ge\frac1{\sqrt2}-\frac13>\frac{11}{30}.
\]

For \(0<w<\varepsilon/4\) and \(j=1,2,3\), set

\[
\mu_{j,w,\varepsilon}(u)=\frac2w
\cos^2\left(\frac{\pi(u-j\varepsilon)}w\right)
\mathbf1_{|u-j\varepsilon|<w/2},
\]

\[
\rho_{a,j}^{w,\varepsilon}(x,u)=\rho_a(x)\mu_{j,w,\varepsilon}(u).
\]

These are probability densities with pairwise disjoint label supports. Their three-dimensional Coulomb coefficients are

\[
J_{aj,bk}^{w,\varepsilon}
=\iint\frac{\rho_{a,j}^{w,\varepsilon}(r)
\rho_{b,k}^{w,\varepsilon}(r')}{|r-r'|}\,dr\,dr'.
\]

As \(\varepsilon\to0\), with \(w<\varepsilon/4\),

\[
\max_{a,b,j,k}|J_{aj,bk}^{w,\varepsilon}-J_{ab}|\longrightarrow0.
\tag{I.9}
\]

Indeed, after integration against the transverse probability measures, the kernel tends pointwise for \(x\ne y\) to \(1/|x-y|\), and is bounded above by that integrable kernel. This proves all self and cross limits by dominated convergence. In particular, the self-interaction energies remain finite; the limiting support has dimension two, not one. The same limits imply strong convergence in the Coulomb norm to the finite-energy surface distributions.

### An explicit bound for the fixed microgeometry

The planar densities satisfy

\[
\|\rho_A\|_2^2=\|\rho_B\|_2^2=\frac94.
\]

For \(d\ge0\), let \(k_d(x)=|x|^{-1}-(|x|^2+d^2)^{-1/2}\). Direct radial integration gives

\[
k_d\ge0,\qquad \|k_d\|_{L^1(\mathbb R^2)}=2\pi d.
\]

For either pair of the planar densities, Cauchy–Schwarz bounds their correlation function by \(9/4\). Hence

\[
\iint \rho_a(x)\rho_b(y)k_d(x-y)\,dx\,dy
\le\frac{9\pi}{2}d.
\]

All transverse separations in the three layers are at most \(2\varepsilon+w\). Averaging the last inequality over the normalized transverse densities proves

\[
\eta:=\max_{a,b,j,k}|J_{aj,bk}^{w,\varepsilon}-J_{ab}|
\le\frac{9\pi}{2}(2\varepsilon+w).
\tag{I.9a}
\]

Select

\[
\varepsilon=10^{-5},\qquad w=10^{-6}.
\tag{I.9b}
\]

Then \(w<\varepsilon/4\), and \(\pi<22/7\) gives

\[
\eta<\frac{297}{10^6}<\frac{\kappa}{1080}.
\tag{I.9c}
\]

### A uniform finite-model robustness bound

Suppose all these coefficients differ from the ideal ones by at most \(\eta\). Because the spatial orbitals have disjoint supports, the Müller formula is exactly a matrix formula with these coefficients. At trace three,

\[
|D_{\mathrm{actual}}-D_{\mathrm{ideal}}|\le\frac92\eta,
\qquad
|X_{\mathrm{actual}}-X_{\mathrm{ideal}}|\le\frac32\eta.
\]

The exchange estimate uses \(\|\sqrt\gamma\|_{\mathrm{HS}}^2=3\), including all spin indices. Therefore the Müller minimum changes by at most \(6\eta\). The exact interaction expectation in any fixed three-electron state changes by at most \(3\eta\), since there are three electron pairs.

Consequently, keeping the same one-particle matrix (I.4), the strict separation obeys

\[
E_{\mathrm M}^{w,\varepsilon}
-\langle\Psi_*,H^{w,\varepsilon}\Psi_*\rangle
\ge|\delta|\kappa-9\eta.
\tag{I.10}
\]

For the explicit values in (I.9b), equations (I.6), (I.9c), and (I.10) imply

\[
E_{\mathrm M}^{w,\varepsilon}
-\langle\Psi_*,H^{w,\varepsilon}\Psi_*\rangle
>\frac{\kappa}{60}-9\eta
>\frac{30943}{9\cdot10^6}
>\frac1{300}.
\tag{I.10a}
\]

All subsequent limits hold this microgeometry fixed. These rational bounds quantify the first stage, not the final nuclear coordinates.

## 3. Dirichlet dumbbells realize the required one-particle matrix

Fix the thin-layer parameters just selected. In layer \(j\), take the two boxes

\[
\Omega_{A,j}=(0,1)\times(0,1)
\times(j\varepsilon-w/2,j\varepsilon+w/2),
\qquad
\Omega_{B,j}=\Omega_{A,j}+(4,0,0).
\]

Their normalized Dirichlet ground-state densities are precisely those in Section 2. Their common ground energy for \(-\tfrac12\Delta\) is

\[
E_0=\frac{\pi^2}{2}(2+w^{-2}),
\]

and their gap to the next eigenvalue is \(3\pi^2/2\).

Let the planar dumbbell \(D_r\) be the union of the two unit squares \((0,1)^2\), \((4,5)\times(0,1)\), and the connecting strip

\[
(1-r,4+r)\times(1/2-r,1/2+r),\qquad 0<r<1/4.
\]

In layer \(j\), take

\[
\Omega_{r,j}=D_r\times(j\varepsilon-w/2,j\varepsilon+w/2).
\]

Each layer is connected and invariant under reflection across \(s=5/2\). The three layer domains are mutually disjoint and congruent. Their union has connected exterior. All domains are bounded Lipschitz domains; boundary corners cause no problem for Dirichlet forms or capacity. The transverse interval factor remains exact throughout this construction.

### 3.1 Convergence of the first two modes and a uniform gap above their cluster

As \(r\downarrow0\), the Dirichlet form domains converge to the form domain on the disjoint union of the two boxes. This follows directly from compactness in a fixed containing box: bounded-energy sequences have subsequences converging strongly in \(L^2\) and weakly in \(H^1\); their limits vanish almost everywhere off the two boxes; the boxes are Lipschitz, so these limits have zero boundary trace. Conversely, every function supported in the two boxes is an admissible recovery function in every connected domain. The shrinking connecting strip leaves no additional region of positive three-dimensional measure. The global Sobolev bound and the Lipschitz zero-extension characterization are essential here: vanishing volume alone would not identify a Dirichlet form domain. A smooth partition separates the two limiting boxes and applies that characterization to each.

The min–max principle then yields convergence of each fixed eigenvalue. In particular, the first two eigenvalues converge to \(E_0\), while the third converges to the isolated-box first excited energy. Thus there is a fixed positive gap separating the two-dimensional low cluster from all higher modes for all sufficiently small \(r\).

Reflection splits the low cluster into one even and one odd normalized real eigenfunction, denoted \(e_r,o_r\). The ground state on the connected domain is simple and positive, so

\[
E_{e,r}<E_{o,r},\qquad
\theta_r=\frac{E_{o,r}-E_{e,r}}2>0,\qquad\theta_r\to0.
\]

Choose the sign of \(o_r\) so that it is positive on the \(A\) lobe. Then

\[
v_{A,r}=\frac{e_r+o_r}{\sqrt2},\qquad
v_{B,r}=\frac{e_r-o_r}{\sqrt2}
\]

converge strongly in \(H^1\), after extension by zero, to the corresponding normalized isolated-box ground states. Strong \(H^1\) convergence follows from the weak convergence and convergence of the Dirichlet energies. In this basis the unperturbed low-band matrix is exactly

\[
\bar E_r I_2-\theta_r\sigma_x,
\qquad \bar E_r=\frac{E_{e,r}+E_{o,r}}2.
\tag{I.11}
\]

No asymptotic formula for the positive number \(\theta_r\) is required.

### 3.2 A two-dimensional cluster perturbation has a uniform quadratic remainder

Choose a fixed real smooth compactly supported function \(v\) such that

\[
v(s)=s-\frac12\quad(0\le s\le1),\qquad
v(s)=-\left(s-\frac92\right)\quad(4\le s\le5).
\]

It can be chosen with \(v(5-s)=v(s)\), using a smooth interpolation on the connecting region. Its derivatives are fixed and do not depend on \(r\). For small \(|\mu|\), the map

\[
\Phi_\mu(s,t,u)=(s+\mu v(s),t,u)
\]

is a diffeomorphism. It expands the longitudinal length of lobe \(A\) by \(1+\mu\) and contracts that of lobe \(B\) by \(1-\mu\). The same map acts on all three layers.

Put \(J_\mu(s)=1+\mu v'(s)\). Under the unitary Jacobian-weighted pullback from \(\Phi_\mu(\Omega_{r,j})\) to \(\Omega_{r,j}\), the Dirichlet form is exactly

\[
q_{r,\mu}[\psi]=\frac12\int_{\Omega_{r,j}}
\left\{J_\mu^{-2}
\left|\partial_s\psi-\frac{J_\mu'}{2J_\mu}\psi\right|^2
+|\partial_t\psi|^2+|\partial_u\psi|^2\right\}.
\]

Thus the forms have a common form domain for each fixed \(r\) and an expansion

\[
q_{r,\mu}=q_{r,0}+\mu b_r+\mu^2 c_{r,\mu},
\tag{I.12}
\]

where the bounds

\[
|b_r(u,v)|+|c_{r,\mu}(u,v)|
\le C\|u\|_{H^1}\|v\|_{H^1}
\tag{I.13}
\]

hold with constants independent of small \(r\). This uniformity is elementary: the diffeomorphism and its derivatives are fixed smooth functions on a common containing box; the metric coefficients and Jacobian expansions do not involve the neck radius.

Use a contour enclosing the entire two-dimensional low cluster and separated from the higher spectrum by a fixed fraction of the uniform cluster gap. The weighted resolvents on this contour are uniformly bounded. The resolvent expansion of (I.12), followed by the Riesz projection, therefore gives an identification of the perturbed two-dimensional low space with the unperturbed low space under which its effective matrix is

\[
K_r(\mu)=K_r(0)+\mu B_r+O(\mu^2),
\tag{I.14}
\]

with a remainder bound independent of small \(r\). Here \(B_r\) is the matrix of \(b_r\) in the basis \((v_{A,r},v_{B,r})\). The spectral-space identification can be taken as the canonical unitary associated with the nearby spectral projections; its first derivative has no within-cluster component, so the first-order term is precisely this form matrix.

For clarity, no division by \(E_{o,r}-E_{e,r}\) occurs in this statement. The spectral contour surrounds both modes. Equivalently, the second-order Schur-complement correction contains only the resolvent on the high-energy complement. Its weighted operator norm is controlled by the fixed gap above the cluster, even while the internal splitting tends to zero.

Here is a bounded-resolvent justification of the uniform assertion. Put \(A_r=H_{r,0}+1\). The sandwiched form difference

\[
C_r(\mu)=A_r^{-1/2}(H_{r,\mu}-H_{r,0})A_r^{-1/2}
\]

is a bounded operator with an operator-norm expansion \(\mu C_{r,1}+O(\mu^2)\), uniformly in \(r\), by (I.13). On the fixed cluster contour,

\[
(H_{r,\mu}-z)^{-1}
=A_r^{-1/2}
\left[I-(z+1)A_r^{-1}+C_r(\mu)\right]^{-1}
A_r^{-1/2}.
\]

At \(\mu=0\), the norm of the middle inverse is

\[
\sup_{\lambda\in\sigma(H_{r,0})}
\frac{\lambda+1}{|\lambda-z|},
\]

which is at most \(1+(|z|+1)/\operatorname{dist}(z,\sigma(H_{r,0}))\). It is uniformly bounded by the fixed cluster gap and bounded cluster energy. Its constant and the resulting parameter radius can depend strongly on the previously fixed transverse width; uniformity in that width is not asserted. A Neumann series therefore gives a uniform parameter radius and uniform second-order resolvent remainders. Contour integration gives the same bounds for both the spectral projection \(P_r(\mu)\) and the bounded finite-rank operator \(H_{r,\mu}P_r(\mu)\). The canonical isometry

\[
U_r(\mu)=P_r(\mu)P_r(0)
\left[P_r(0)P_r(\mu)P_r(0)\right]^{-1/2}
\]

also has a uniform second-order expansion on the two-dimensional starting subspace. Its derivative at zero maps that subspace into its orthogonal complement. Consequently, differentiating \(U_r(\mu)^*H_{r,\mu}U_r(\mu)\) at zero leaves exactly the restricted form derivative \(B_r\); the two terms from the isometry derivative vanish because \(H_{r,0}\) preserves the starting subspace. This proves (I.14), with constants independent of the vanishing internal level splitting.

### 3.3 The first-order diagonal bias

The form derivative can be read directly from the exact pullback formula:

\[
b_r[\psi]=-\int v'(s)|\partial_s\psi|^2
-\frac12\int v''(s)
\operatorname{Re}(\partial_s\psi\,\overline\psi).
\tag{I.15a}
\]

On lobe \(A\), \(v'=1\) and \(v''=0\); on lobe \(B\), \(v'=-1\) and \(v''=0\). The normalized isolated-box ground state has \(\|\partial_s\varphi\|_2^2=\pi^2\). Strong \(H^1\) convergence of the localized modes and the fixed coefficient bounds in (I.13) therefore imply

\[
B_r\longrightarrow-\pi^2\sigma_z,
\tag{I.15}
\]

The cross matrix elements vanish because the limiting modes have disjoint supports. This explicit calculation requires neither a boundary shape-derivative theorem nor convergence of normal derivatives at the neck. If the indicated reflection symmetry of \(v\) is imposed, the real first-order matrix is already proportional to \(\sigma_z\) for each \(r\); only its coefficient needs to converge.

### 3.4 Selecting the physical scale and bias

Define

\[
a_r=\frac{\theta_r}{\kappa\tau_*},\qquad
\mu_r=\frac{a_r\kappa d_*}{\pi^2}.
\tag{I.16}
\]

Then \(a_r\to0\), \(\mu_r=O(a_r)\), and (I.11), (I.14), and (I.15) give

\[
K_r(\mu_r)-\bar E_r I_2
=a_r\kappa
\begin{pmatrix}-d_*&-\tau_*\\-\tau_*&d_*\end{pmatrix}
+o(a_r).
\tag{I.17}
\]

The first-order matrix error is \(\mu_r(B_r+\pi^2\sigma_z)=o(a_r)\); the second-order error is \(O(a_r^2)\). The diagonal bias and the tunnel splitting are thus controlled at the same scale without needing a quantitative asymptotic for tunnelling.

Let \(\Omega_r\) denote the union of the three deformed dumbbells. The six spatial low modes are three identical copies of (I.17). Physical spin doubles the low-band dimension to twelve. Their gap to all remaining modes remains uniformly positive. The low orbitals converge strongly in \(H^1\) to the six isolated-box orbitals. To see that the perturbation preserves this convergence, the same weighted resolvent expansion gives

\[
\|A_r^{1/2}(P_r(\mu)-P_r(0))\|=O(|\mu|)
\]

uniformly in small \(r\). The canonical identification therefore changes a normalized low vector by \(O(|\mu|)\) in the form norm. The Jacobian-weighted maps and their inverses are uniformly bounded on \(H^1\). Applying them to the already strongly convergent unperturbed modes and then using their strong convergence to the identity on each fixed limiting mode gives strong \(H^1\) convergence of the physical zero extensions. Consequently, all four-orbital Coulomb matrix elements converge. For example, this follows from \(H^1\) convergence, interpolation into \(L^{12/5}\), and the Hardy–Littlewood–Sobolev inequality. In the limit, orbital products from distinct supports vanish, leaving exactly the coefficient model from Section 2.

## 4. Consequence of the nonlinear truncation theorem

For the full Dirichlet Laplacian on \(\Omega_r\), subtract the scalar \(\bar E_r\) per particle and consider the weak-coupling functional

\[
\mathcal F_{r,\mathrm M}(\gamma)
=\operatorname{Tr}\left[\left(-\frac12\Delta_{\Omega_r}-\bar E_r\right)\gamma\right]
+a_r W_{\mathrm M}(\gamma),
\quad 0\le\gamma\le1,\quad\operatorname{Tr}\gamma=3.
\]

Its one-particle operator meets the hypotheses of the truncation theorem in Part II:

1. a fixed twelve-dimensional physical-spin low band with matrix \(a_rh_*+o(a_r)\);
2. a fixed positive gap above that band;
3. the form bound \(-\tfrac12\Delta\le h_r+C\) with \(C\) independent of small \(r\), since \(\bar E_r\to E_0\);
4. convergence of every low-band Coulomb coefficient.

The theorem in Part II yields

\[
\inf\mathcal F_{r,\mathrm M}
=a_rE_{\mathrm M}^{w,\varepsilon}+o(a_r).
\tag{I.18}
\]

The finite effective state \(\Psi_*\), embedded into the low band, gives an exact fermionic trial state with energy

\[
a_r\langle\Psi_*,H^{w,\varepsilon}\Psi_*\rangle+o(a_r).
\tag{I.19}
\]

By (I.10), the leading difference between (I.18) and (I.19) is strictly positive. Hence for all sufficiently small members of this sequence,

\[
E_{\mathrm Q}^{\Omega_r}(a_r)<E_{\mathrm M}^{\Omega_r}(a_r),
\tag{I.20}
\]

where the argument denotes the coefficient of the Coulomb interaction. The exact energy needs only the upper trial bound; no exact-state compactness theorem is required here.

Finally scale the spatial domain to \(a_r\Omega_r\). Multiplication of its physical unit-coupling Hamiltonian by \(a_r^2\) gives the unscaled kinetic operator plus \(a_rW\). The same scaling holds for the Müller functional. Therefore (I.20) is equivalent to a strict counterexample with the ordinary unit Coulomb coefficient on the fixed bounded domain \(a_r\Omega_r\), for any sufficiently small selected \(r\).


---

# Part II. Nonlinear spectral truncation of the Müller minimum

## Scope

This lemma controls the full Muller variational problem, including density matrices with occupation outside a prescribed low spectral band. It is not an ordinary Rayleigh--Ritz argument: the square-root exchange term requires a separate continuity estimate.

The lemma applies to the physical spin space and to Dirichlet domains that vary with the small parameter. All kinetic energies and traces of unbounded operators are quadratic-form traces. In the Dirichlet case, functions and kernels are extended by zero when Coulomb integrals or full-space Sobolev estimates are used.

The Coulomb interaction in this lemma is multiplied by the same small parameter that scales the low-band one-particle matrix. This hypothesis is essential.

## 1. Definitions and hypotheses

Fix a positive integer \(N\), a finite spin multiplicity \(q\), and an integer \(d\ge N\). For each sufficiently small \(a>0\), let \(\mathfrak H_a\) be either \(L^2(\mathbb R^3;\mathbb C^q)\) or a Dirichlet subspace \(L^2(\Omega_a;\mathbb C^q)\), identified with its zero extension where appropriate. Let \(h_a\) be a self-adjoint one-particle operator with a closed semibounded form.

Write

\[
T(\gamma)=\frac12\operatorname{Tr}(-\Delta\gamma),
\qquad
\rho_\gamma(x)=\sum_{\sigma=1}^q\gamma(x,\sigma;x,\sigma),
\]

\[
D(\rho)=\frac12\iint\frac{\rho(x)\rho(y)}{|x-y|}\,dx\,dy,
\qquad
X(K)=\frac12\sum_{\sigma,\tau}\iint
\frac{|K(x,\sigma;y,\tau)|^2}{|x-y|}\,dx\,dy,
\]

and \(W_M(\gamma)=D(\rho_\gamma)-X(\sqrt\gamma)\).

Assume there are constants \(C,L,g>0\), independent of small \(a\), and a spectral projection \(P_a\) of \(h_a\), such that

\[
\operatorname{rank}P_a=d,\qquad Q_a=1-P_a,
\tag{II.1}
\]

\[
\|P_ah_aP_a\|\le La,
\qquad
Q_ah_aQ_a\ge gQ_a,
\tag{II.2}
\]

and the kinetic comparison holds as forms:

\[
-\frac12\Delta\le h_a+C.
\tag{II.3}
\]

The rank in (II.1) includes spin. In the application there are six spatial low modes and two spin states, so \(d=12\) and \(N=3\).

Define

\[
\mathcal F_a(\gamma)=\operatorname{Tr}(h_a\gamma)+aW_M(\gamma),
\qquad
E_M(a)=\inf_{\substack{0\le\gamma\le1\\\operatorname{Tr}\gamma=N}}
\mathcal F_a(\gamma),
\tag{II.4}
\]

where the infimum is over the finite form-energy domain. The comparison (II.3) ensures finite kinetic energy on this domain. Finite kinetic energy and finite trace imply finiteness of the direct and exchange Coulomb terms used below.

Choose an isometry \(U_a:\mathbb C^d\to\operatorname{Ran}P_a\), and define the finite-band problem

\[
e_a=\min_{\substack{0\le A\le I_d\\\operatorname{Tr}A=N}}
\left\{
a^{-1}\operatorname{Tr}(U_a^*h_aU_a A)
+W_M(U_aAU_a^*)
\right\}.
\tag{II.5}
\]

This minimum exists because the finite-dimensional admissible set is compact and its objective is continuous, including at zero eigenvalues of \(A\).

**Truncation conclusion.** There is a constant \(C_1\), independent of sufficiently small \(a\), for which

\[
a e_a-C_1a^{5/4}\le E_M(a)\le a e_a.
\tag{II.6}
\]

Consequently, if

\[
a^{-1}U_a^*h_aU_a\longrightarrow h_{\rm eff}
\tag{II.7}
\]

in matrix operator norm, and all four-orbital Coulomb matrix elements in this basis converge, then

\[
E_M(a)=aE_M^{\rm eff}+o(a).
\tag{II.8}
\]

The constants may depend on a previously fixed thin-layer geometry. They must be uniform in the subsequent low-band parameter \(a\). If \(C\), \(L\), or \(g^{-1}\) diverges along a joint limit, (II.6) cannot be used without a new rate estimate.

## 2. Basic Coulomb estimates

Applying the hydrogen form inequality columnwise to \(\sqrt\gamma\) gives

\[
T(\gamma)-bX(\sqrt\gamma)\ge-\frac{b^2N}{8}
\qquad(b>0).
\]

Optimization in \(b\) yields

\[
X(\sqrt\gamma)\le\sqrt{\frac{NT(\gamma)}2}.
\tag{II.9}
\]

The Hoffmann--Ostenhof and Sobolev inequalities give

\[
\|\rho_\gamma\|_3\le C_S T(\gamma),
\qquad \|\rho_\gamma\|_1=\operatorname{Tr}\gamma.
\tag{II.10}
\]

Interpolation between these two spaces gives membership in \(L^{6/5}\), and Hardy--Littlewood--Sobolev bounds the direct Coulomb form.

We also use the following kernel estimate. If \(S,R\) are square-root kernels with finite kinetic energy, then translated Hardy in the first spatial variable and Cauchy--Schwarz imply

\[
\begin{aligned}
|X(S)-X(R)|
&\le\frac12\iint\frac{|S-R|\,|S+R|}{|x-y|}\,dx\,dy\\
&\le\|S-R\|_{\rm HS}
\|\nabla_x(S+R)\|_{\rm HS}.
\end{aligned}
\tag{II.11}
\]

Spin indices are summed in this formula. Indeed, for each fixed second coordinate, Hardy gives

\[
\int\frac{|K(x,y)|^2}{|x-y|^2}\,dx
\le4\int|\nabla_xK(x,y)|^2\,dx.
\]

The constants in (II.11) therefore agree with the normalization of \(X\) above.

## 3. Near minimizers have uniformly bounded kinetic energy and small high-band mass

A trace-\(N\) density matrix supported in \(P_a\) is admissible because \(d\ge N\). For any positive \(A=P_aAP_a\), (II.2)--(II.3) give

\[
T(A)\le(C+La)\operatorname{Tr}A.
\tag{II.12}
\]

Thus finite-band trial states of trace \(N\) have uniformly bounded kinetic and Coulomb energies, and \(E_M(a)\le C_0a\) for some fixed \(C_0\).

Let \(\gamma\) be an approximate minimizer with \(\mathcal F_a(\gamma)\le C_0a+a^2\). Put

\[
H=\operatorname{Tr}(h_a\gamma),
\qquad m=\operatorname{Tr}(Q_a\gamma).
\]

Spectrality of \(P_a\) and (II.2) imply

\[
H\ge-LaN+gm,
\tag{II.13}
\]

while (II.3) gives \(T(\gamma)\le H+CN\). Since \(D\ge0\), (II.9) yields

\[
\mathcal F_a(\gamma)
\ge H-a\sqrt{\frac N2(H+CN)}.
\tag{II.14}
\]

To read (II.14) without a sign ambiguity, set \(H'=H+LaN\ge0\). Its right side is bounded below by

\[
H'-LaN-a\sqrt{\frac N2(H'+CN)}.
\]

Using \(\sqrt{x+y}\le\sqrt x+\sqrt y\) and Young's inequality shows that this is at least \(H'/2-C_2a-C_3a^2\). The upper bound on the approximate-minimizer energy therefore proves

\[
H=O(a),\qquad T(\gamma)=O(1),\qquad m=O(a),
\tag{II.15}
\]

with constants uniform over such near minimizers.

## 4. Compression and the square-root exchange error

Suppress the subscript \(a\) and set \(A=P\gamma P\). Then

\[
0\le A\le P,\qquad\operatorname{Tr}A=N-m.
\]

Factoring the off-diagonal block through \(\sqrt\gamma\) gives

\[
\|P\gamma Q\|_1
\le\|P\sqrt\gamma\|_{\rm HS}
\|\sqrt\gamma Q\|_{\rm HS}
\le\sqrt{Nm}.
\]

Consequently,

\[
\|\gamma-A\|_1\le m+2\sqrt{Nm}=O(m^{1/2}).
\tag{II.16}
\]

The Powers--Stoermer inequality implies

\[
\|\sqrt\gamma-\sqrt A\|_{\rm HS}^2
\le\|\gamma-A\|_1,
\qquad
\|\sqrt\gamma-\sqrt A\|_{\rm HS}=O(m^{1/4}).
\tag{II.17}
\]

The square-root gradient identity is

\[
\|\nabla_x\sqrt\gamma\|_{\rm HS}^2=2T(\gamma).
\]

For \(A\), (II.12) gives a uniform kinetic bound as well. Applying (II.11) to the difference and sum of the two square roots therefore yields

\[
|X(\sqrt\gamma)-X(\sqrt A)|=O(m^{1/4}).
\tag{II.18}
\]

This step controls the off-band exchange contribution. It does not assume that \(\gamma\) commutes with \(P\), and it includes the cross blocks between the low and high spaces.

## 5. Direct-energy error

For a self-adjoint trace-class operator \(B\), its diagonal density obeys \(\|\rho_B\|_1\le\|B\|_1\); this follows from its positive and negative parts. Therefore (II.16) gives

\[
\|\rho_\gamma-\rho_A\|_1=O(m^{1/2}).
\]

The two densities have uniformly bounded \(L^3\) norms by (II.10), (II.12), and (II.15). Interpolation yields

\[
\|\rho_\gamma-\rho_A\|_{6/5}
\le\|\rho_\gamma-\rho_A\|_1^{3/4}
\|\rho_\gamma-\rho_A\|_3^{1/4}
=O(m^{3/8}).
\tag{II.19}
\]

The sum of the two densities has bounded \(L^{6/5}\) norm. Applying Hardy--Littlewood--Sobolev to the difference of the two quadratic Coulomb forms gives

\[
|D(\rho_\gamma)-D(\rho_A)|=O(m^{3/8}).
\tag{II.20}
\]

## 6. Restoring the missing trace inside the low band

Compression alone does not preserve the prescribed particle number. If \(m>0\), define

\[
\eta=\frac{m}{d-N+m}(P-A),
\qquad \widehat A=A+\eta.
\tag{II.21}
\]

If \(m=0\), set \(\eta=0\). The fraction in (II.21) lies in \([0,1]\) because \(d\ge N\). When \(d=N\) and \(m>0\), it equals one. Thus

\[
0\le\widehat A\le P,\qquad
\operatorname{Tr}\widehat A=N,
\qquad\eta\ge0,\qquad\operatorname{Tr}\eta=m.
\]

Since \(\eta\) is supported in the low band,

\[
|\operatorname{Tr}(h_a\eta)|\le La m,
\qquad T(\eta)\le(C+La)m.
\tag{II.22}
\]

The density of \(\eta\) has \(L^1\) norm \(m\) and \(L^3\) norm \(O(m)\), so its \(L^{6/5}\) norm is \(O(m)\). Consequently,

\[
|D(\rho_{\widehat A})-D(\rho_A)|=O(m).
\tag{II.23}
\]

Powers--Stoermer and (II.11), with the uniform low-band kinetic bounds, also give

\[
\|\sqrt{\widehat A}-\sqrt A\|_{\rm HS}\le\sqrt m,
\qquad
|X(\sqrt{\widehat A})-X(\sqrt A)|=O(m^{1/2}).
\tag{II.24}
\]

Thus trace restoration costs only \(O(am)+aO(m+m^{1/2})\) in the full functional.

## 7. Proof of the truncation bound

Because \(P_a\) is a spectral projection, the one-particle form trace decomposes without a cross term, and the high-space contribution is nonnegative:

\[
\operatorname{Tr}(h_a\gamma)
=\operatorname{Tr}(h_aA)+\operatorname{Tr}(h_aQ_a\gamma Q_a)
\ge\operatorname{Tr}(h_aA).
\]

Combining this fact with (II.18), (II.20), and (II.22)--(II.24) gives

\[
\begin{aligned}
\mathcal F_a(\gamma)
\ge{}&\operatorname{Tr}(h_a\widehat A)+aW_M(\widehat A)\\
&-La m-C_4a(m^{1/4}+m^{3/8}+m^{1/2}+m).
\end{aligned}
\tag{II.25}
\]

The first line is at least \(ae_a\), since \(\widehat A\) is an admissible trace-\(N\) matrix supported in the low band. By (II.15), \(m=O(a)\), so the error in (II.25) is \(O(a^{5/4})\). Letting the near-minimization error tend to zero proves the lower bound in (II.6).

The upper bound in (II.6) follows by taking a finite-band minimizer from (II.5) as a trial density matrix in the unrestricted problem. This completes the nonlinear truncation proof.

## 8. Identification of the limiting finite model

Assume (II.7), and write \(u_{i,a}=U_ae_i\). In addition, assume convergence of every matrix element of the Coulomb multiplication operator on two low-band particles:

\[
\left\langle u_{i,a}\otimes u_{j,a},
|x-y|^{-1}(u_{k,a}\otimes u_{\ell,a})\right\rangle
\longrightarrow V_{ij;k\ell}^{\rm eff}
\qquad(1\le i,j,k,\ell\le d).
\tag{II.26}
\]

These are spinor inner products. Both the direct and the square-root exchange terms are finite sums of these coefficients multiplied, respectively, by entries of \(A\) and by entries of \(\sqrt A\). The admissible set is compact; all entries of both matrices are uniformly bounded there. Thus (II.26) gives uniform convergence of \(W_M(U_aAU_a^*)\) to a continuous finite-dimensional functional \(W_M^{\rm eff}(A)\), including on its boundary.

Together with (II.7), this proves uniform convergence of the objective in (II.5), and hence

\[
e_a\longrightarrow
E_M^{\rm eff}
=\min_{\substack{0\le A\le I_d\\\operatorname{Tr}A=N}}
\{\operatorname{Tr}(h_{\rm eff}A)+W_M^{\rm eff}(A)\}.
\]

Equation (II.8) follows from (II.6).

For the exact quantum comparison only an upper bound is needed. Given any normalized \(\Psi_{\rm eff}\in\wedge^N\mathbb C^d\), its exterior-power image under \(U_a\) is a physical trial state. Equations (II.7) and (II.26) imply

\[
\langle U_a^{\wedge N}\Psi_{\rm eff},
[\textstyle\sum_i(h_a)_i+a\sum_{i<j}|x_i-x_j|^{-1}]
U_a^{\wedge N}\Psi_{\rm eff}\rangle
=a\langle\Psi_{\rm eff},H_{\rm eff}\Psi_{\rm eff}\rangle+o(a).
\tag{II.27}
\]

If the right-hand finite-state energy is strictly below \(E_M^{\rm eff}\), equations (II.8) and (II.27) preserve that strict ordering for all sufficiently small selected \(a\).

## 9. Applicability boundaries

1. The projection must be a spectral projection of the full one-particle operator. An arbitrary orbital projection does not justify discarding the one-particle cross block.
2. The interaction multiplier is \(a\). Without it, the errors \(O(m^{1/4})\) and \(O(m^{3/8})\) would not be negligible compared with a low-band splitting of order \(a\).
3. The low-band gap, kinetic comparison, and band-energy bound must be uniform in this limit. A previously fixed small geometric parameter may enter their constants.
4. Convergence of the low eigenvalues alone is insufficient. The Coulomb matrix elements in (II.26) must also converge.
5. The trace-restoration step is necessary because \(P_a\gamma P_a\) generally has trace smaller than \(N\).
6. The lemma proves a minimum-energy comparison, not merely a comparison at the original trial state's one-particle density matrix.

The required analytical inputs are the hydrogen form inequality, Hoffmann--Ostenhof and Sobolev inequalities, Hardy--Littlewood--Sobolev, translated Hardy, and Powers--Stoermer. No AI-generated mathematical result is used as an external lemma.

---

# Part III. Fixing a smooth Dirichlet region

Part I, together with Part II, gives the input gap used in the following lemma.

## 1. A strict Dirichlet gap survives passage to an inner smooth domain

### Lemma III.1

Let \(\Omega\subset\mathbb R^3\) be bounded and Lipschitz, with connected exterior \(\mathbb R^3\setminus\overline\Omega\). Suppose

\[
d=E_{M,\Omega}^D-E_{Q,\Omega}^D>0.
\]

Then there is a bounded open set \(G\) with compact smooth boundary, finitely many connected components, \(\overline G\subset\Omega\), and connected exterior, such that

\[
E_{M,G}^D-E_{Q,G}^D>\frac d2.
\]

### Proof

Choose a normalized antisymmetric Dirichlet trial state with energy less than \(E_{Q,\Omega}^D+d/4\). Smooth compactly supported functions are dense in \(H_0^1(\Omega^N)\). Antisymmetrization is a bounded projection in this Sobolev space and preserves compact support inside \(\Omega^N\). After approximation and normalization, we obtain

\[
\Phi\in C_c^\infty(\Omega^N;\mathbb C^{q^N}),\qquad
\|\Phi\|_2=1,
\]

which is antisymmetric and has energy less than \(E_{Q,\Omega}^D+d/2\).

For completeness, this approximation also controls the Coulomb energy. Translated Hardy in the coordinate \(x_i\), with all other variables held fixed, gives

\[
\left\|\frac{F}{|x_i-x_j|}\right\|_2
\le2\|\nabla_{x_i}F\|_2.
\]

Therefore

\[
\left|\int\frac{|F|^2-|H|^2}{|x_i-x_j|}\right|
\le2\|F-H\|_2\|\nabla_{x_i}(F+H)\|_2.
\]

The exact repulsion is consequently continuous under strong Sobolev approximation. The formula applies componentwise in spin and also to complex functions, because the difference of squared moduli is the real part of a difference-times-conjugate-sum product.

Let \(K\Subset\Omega\) be the union of the coordinate projections of \(\operatorname{supp}\Phi\). Take a smooth cutoff \(f\in C_c^\infty(\Omega)\) equal to one near \(K\). For a regular value \(c\in(0,1)\), the set

\[
D=\{f>c\}
\]

has smooth compact boundary, contains \(K\), and satisfies \(\overline D\subset\Omega\). Its boundary is a compact smooth manifold and therefore has finitely many components. The number of bounded complementary components is finite as well.

Fill all bounded components of \(\mathbb R^3\setminus\overline D\), together with their bounding inner boundary components. Equivalently, if \(U_\infty\) is the unbounded component of \(\mathbb R^3\setminus\overline D\), set

\[
G=\mathbb R^3\setminus\overline{U_\infty}.
\]

This removes some complete components of the smooth boundary and creates no new boundary singularities. The exterior of \(G\) is connected.

The filling remains strictly inside \(\Omega\). Indeed, every point outside \(\overline\Omega\) can be connected to infinity in that open connected exterior, which is disjoint from \(\overline D\). Every point of \(\partial\Omega\) also lies in the unbounded component of the complement of \(\overline D\): the positive distance from \(\overline D\) to \(\partial\Omega\), together with a local exterior cone, connects it to the exterior of \(\Omega\). Thus no bounded complementary component of \(D\) contains a point of \(\Omega^c\). Its boundary is contained in \(\partial D\Subset\Omega\), so its closure is also contained in \(\Omega\). There are only finitely many such components, hence \(\overline G\subset\Omega\).

Zero extension embeds every Müller admissible matrix on \(G\) into the admissible class on \(\Omega\), preserving its kinetic and interaction terms. Hence

\[
E_{M,G}^D\ge E_{M,\Omega}^D.
\]

The chosen exact trial state is admissible on \(G^N\), so

\[
E_{Q,G}^D<E_{Q,\Omega}^D+\frac d2.
\]

Subtracting proves the assertion. No convergence theorem for Müller minima under smooth domain exhaustion is needed.

Fix one such region \(G\) for the rest of the proof. All subsequent constants are allowed to depend on this fixed region and on its finite coordinate atlas.

---


# Part IV. Replacing the capacitary surface by unit point nuclei

All constants in this part are independent of the large barrier parameter and the number of nuclei. The surface and its finite atlas are already fixed. The estimates apply to every vector in the full Sobolev form domain.

## 1. Fixed capacitary geometry

Let \(G\) be a bounded smooth open set in three-dimensional space, with connected exterior and finitely many components. Its boundary \(S\) is a compact smooth embedded surface. No restriction on its genus is required; Section 2 constructs the necessary finite quadrilateral coordinate partition from a smooth triangulation. The fixed-region hypothesis is supplied by Part III.

Let \(u\) be its capacitary potential, normalized by

\[
 u=1\quad\text{on }\overline G,\qquad
 \Delta u=0\quad\text{outside }\overline G,\qquad
 u(x)\to0\quad (|x|\to\infty).
\]

Then

\[
 u(x)=\int_S\frac{\sigma(y)}{|x-y|}\,dS(y),
 \qquad \sigma=-\frac1{4\pi}\partial_nu>0.
\tag{IV.1}
\]

Here \(n\) points from the domain into its exterior. Smooth boundary regularity and the Hopf lemma show that \(\sigma\) is smooth and strictly positive on \(S\); compactness gives a positive minimum and finite bounds for all fixed derivatives. Write \(\nu=\sigma\,dS\) and \(b=1-u\).

There is an exterior tubular neighborhood, with coordinates \((s,t)\), \(s\in S\), \(0<t<t_0\), in which

\[
 b(s,t)\ge c_0 t
\tag{IV.2}
\]

for a fixed positive constant. Indeed, the exterior normal derivative of \(b\) is \(4 \pi \sigma\), whose minimum is positive. The tubular Jacobian and its inverse are uniformly bounded there. A two-sided tubular neighborhood will also be used for estimates that do not involve the barrier.

Define the nonnegative shifted capacitary form

\[
 q_M[f]=\frac12\|\nabla f\|_2^2+M\int b|f|^2,
 \qquad f\in H^1(\mathbb R^3).
\tag{IV.3}
\]

Its Coulomb nuclear source is \(M \nu\), whose total mass grows with \(M\).

## 2. Fixed surface coordinates with exactly uniform source measure

Partition \(S\), up to boundary curves of surface measure zero, into finitely many quadrilateral patches \(S_l\). Here is a construction valid also when a component has handles. Take a finite nondegenerate smooth triangulation of the compact smooth surface, in the sense of [C2, Section 10(B)]. The simplex parameterizations extend smoothly to neighborhoods of their closed reference triangles and have rank two there. This supplies fourth-derivative bounds up to every edge and vertex; the triangulation is fixed before the discretization limit. Divide each reference triangle into three convex quadrilaterals by joining its barycenter to its three edge midpoints. A convex nondegenerate quadrilateral is the image of the closed unit square under its bilinear coordinate map; that map has a positive Jacobian throughout and is a fixed smooth diffeomorphism of manifolds with corners. Composing with the triangle parameterization gives the required patch map. Because the triangulation and the subdivision are finite and fixed, all derivatives and inverse Lipschitz constants needed here are finite. For embedded-sphere components, the six cubed-sphere patches composed with a smooth surface diffeomorphism give a more explicit alternative.

Thus there are fixed smooth regular maps from the closed unit square to each patch, injective on the patch, with smooth inverse coordinates. The finite patch geometry is nondegenerate at its edges and corners. No uniform constants over a varying triangulation or a degenerating surface are needed.

Put

\[
 c_l=\nu(S_l)>0.
\]

The coordinates can be adjusted so that maps \(F_l\) satisfy

\[
 (F_l)_*(ds\,dt)=c_l^{-1}\nu|_{S_l}.
\tag{IV.4}
\]

Here is an explicit adjustment. If an initial chart pulls the normalized measure back to \(a(s,t)\,ds\,dt\), then \(a\) is smooth, positive and integrates to one. Set

\[
 p(s)=\int_0^1a(s,t)\,dt,
 \quad T_1(s)=\int_0^s p(\xi)\,d\xi,
 \quad T_2(s,t)=p(s)^{-1}\int_0^t a(s,\eta)\,d\eta.
\]

The map \(T=(T_1,T_2)\) is a smooth diffeomorphism of the square, with determinant \(a\). Composing the initial chart with \(T^{-1}\) proves (IV.4). All derivatives through order four and the bi-Lipschitz constants are fixed, independent of subsequent discretization.

In particular,

\[
 W_l(x):=\int_{[0,1]^2}\frac{ds\,dt}{|x-F_l(s,t)|}
 =c_l^{-1}\int_{S_l}\frac{d\nu(y)}{|x-y|}
\tag{IV.5}
\]

is bounded uniformly in \(x\). This follows from bounded surface density and the uniform area bound \(\operatorname{area}(S\cap B(x,r))\le Cr^2\) for small \(r\), which makes the inverse-distance singularity integrable on a surface.

## 3. Quantizing the finite patch masses with an absolutely vanishing error

There is a sequence of positive integers \(M_k\to \infty\) and positive integers \(n_{l,k}\) such that

\[
 \delta_{l,k}=4n_{l,k}-M_kc_l\longrightarrow0
 \quad\text{for every }l.
\tag{IV.6}
\]

To prove this, apply simultaneous Dirichlet approximation to the finitely many numbers \(c_l/4\). Its pigeonhole proof considers \(Q^L+1\) multiples modulo one in \(Q^L\) equal small boxes. It yields an integer \(1\le M\le Q^L\) whose multiples of all these numbers are within \(1/Q\) of integers. If the resulting integers \(M\) have an unbounded subsequence, this gives (IV.6). If they stay bounded along infinitely many \(Q\), some fixed positive integer is an exact simultaneous denominator, and its unbounded multiples give (IV.6) with zero errors.

Define the positive surface measure

\[
 \nu'_k|_{S_l}=\frac{4n_{l,k}}{c_l}\nu|_{S_l}.
\tag{IV.7}
\]

Its total mass on a patch is exactly \(4n_{l,k}\). Its potential differs from the desired capacitary potential by

\[
 \nu'_k*|\cdot|^{-1}-M_ku
 =\sum_l\delta_{l,k}W_l,
\]

so

\[
 \left\|\nu'_k*|\cdot|^{-1}-M_ku\right\|_\infty
 \le\eta_k,\qquad \eta_k\to0.
\tag{IV.8}
\]

This is an absolute error tending to zero. Ordinary rounding with an \(O(1)\) mass error would not prove (IV.8) and is not used.

## 4. Exactly unit nodes and their geometry

For any integer \(n\), the unit square can be partitioned into \(n\) equal-area rectangles whose side lengths lie between fixed multiples of \(n^{-1/2}\). To see this, choose \(k=\lfloor\sqrt n\rfloor\) rows and integers \(n_i\) differing by at most one, with sum \(n\). Give row \(i\) height \(n_i/n\) and divide it into \(n_i\) equal-width cells. Each cell has area \(1/n\); its height and width are comparable to \(n^{-1/2}\).

Use this partition with \(n=n_{l,k}\) in chart \(l\). In each rectangle take the four tensor-product Gauss nodes: in each coordinate they are the midpoint plus or minus the side length divided by \(2\sqrt3\). Their equal-weight rule is exact for every polynomial of total degree at most three. This is verified from the one-dimensional moments of orders zero through three, followed by the tensor product.

Under the measure \(\nu'_k\), each reference cell has mass

\[
 4n_{l,k}\,|Q|=4.
\]

Consequently each of its four mapped Gauss nodes carries charge exactly one. Let the resulting distinct physical points be \(R_{j,k}\) and put

\[
 V_k(x)=\sum_{j=1}^{K_k}\frac1{|x-R_{j,k}|},
 \qquad K_k=4\sum_l n_{l,k}.
\tag{IV.9}
\]

No charge is rounded at this stage. All charges are exactly one by construction.

Write \(h_k=M_k^{-1/2}\). Since \(n_{l,k}\) is comparable to \(M_k\), the mapped cells have diameter comparable to \(h_k\); their surface areas are comparable to \(h_k^2\). The nodes are separated by at least \(c h_k\). Within a chart this follows from the Gauss nodes' fixed positive relative distance from every cell edge and the bi-Lipschitz map. Across chart edges, sufficiently close points on this fixed compact embedded surface have intrinsic distance at most a fixed multiple of their ambient distance. Every surface path from a node to a different patch crosses the first patch boundary, at a distance at least a fixed multiple of the cell size. Thus the ambient node separation also has that lower bound. Pairs outside this fixed local range are automatically separated for sufficiently small cell size; matching the two grids across a seam is unnecessary. Distinct components of the fixed surface have positive separation. Thus balls about the nodes of radius any fixed multiple of \(h_k\) have uniformly bounded overlap.

For brevity the rest of the proof suppresses the subscript \(k\) on \(h\) and \(M\).

## 5. The Coulomb cubature error

Let \(d(x)=\operatorname{dist}(x,S)\). There is a fixed \(R_0\) such that, away from the point nuclei,

\[
 \begin{split}
 |V_k(x)-M_ku(x)|\le{}&\eta_k+Ch^2
 +\frac{Ch^2}{(d(x)+h)^3}\\
 &+C\sum_j
 \frac{\mathbf1_{|x-R_{j,k}|<R_0h}}{|x-R_{j,k}|}.
 \end{split}
\tag{IV.10}
\]

The constant \(Ch^2\) must be retained: nonlinear chart derivatives can produce inverse-square far-field terms. A global bound containing only \(h^2 d^{-3}\) would be unjustified.

### Far cells

In a reference cell \(Q\) of diameter \(O(h)\), exactness through degree three gives

\[
 \left|4n_l\int_Q K_x(F_l(z))\,dz
 -\sum_{\alpha=1}^4K_x(F_l(z_{Q,\alpha}))\right|
 \le Ch^4\sup_Q|D^4(K_x\circ F_l)|,
\tag{IV.11}
\]

where \(K_x(y)=|x-y|^{-1}\). The power follows from \(4n_l |Q|=4\) and the fourth-order Taylor remainder; it is not the second-order midpoint rule.

For a cell whose image is farther than a sufficiently large fixed multiple of \(h\) from \(x\), all relevant distances inside that image are comparable. The chain rule yields

\[
 |D^4(K_x\circ F_l)|
 \le C\sum_{p=2}^{5}|x-F_l(z)|^{-p}.
\]

Summing (IV.11), using cell areas comparable to \(h^2\), bounds the far-cell error by

\[
 Ch^2\int_{S\setminus B(x,ch)}
 \sum_{p=2}^{5}|x-y|^{-p}\,dS(y).
\]

The surface area growth estimate gives the bound

\[
 Ch^2\left[1+(d(x)+h)^{-3}\right].
\tag{IV.12}
\]

For \(p=2\), the local integral is at most logarithmic, and is dominated by the displayed bound. For \(p=3,4,5\), integrate the area growth estimate starting at a distance comparable to \(\max\{d,h\}\).

### Near cells

Only a uniformly bounded number of cells can have images within a fixed multiple of \(h\) from \(x\). Their continuous source density is bounded by \(CM=Ch^{-2}\), so their total continuous contribution is at most

\[
 Ch^{-2}\int_{S\cap B(x,Ch)}|x-y|^{-1}\,dS(y)
 \le C h^{-1}.
\]

Their discrete contribution is bounded by the singular sum in (IV.10). The continuous bound is absorbed into \(Ch^2/(d+h)^3\), because near cells occur only when \(d\le Ch\). Combining this with (IV.8) and (IV.12) proves (IV.10).

In particular, on every fixed set at positive distance from the surface, the cubature error is an absolute \(o(1)\). There is no surviving low-frequency \(O(1)\) curvature or centroid bias.

## 6. A uniform form bound, including the nuclear cores

Let \(\operatorname{Tr}_S f\) denote the Sobolev boundary trace on the fixed smooth surface. Equation (IV.10) implies

\[
 \left|\int(V_k-M_ku)|f|^2\right|
 \le(\eta_k+Ch^2)\|f\|_2^2
 +C\|\operatorname{Tr}_Sf\|_{L^2(S)}^2
 +Ch\|\nabla f\|_2^2.
\tag{IV.13}
\]

Here are the details of the two nontrivial terms.

### The smooth boundary-layer weight

In two-sided normal coordinates, the fundamental theorem of calculus gives

\[
 |f(s,t)|^2\le2|f(s,0)|^2
 +2|t|\int_0^{|t|}|\partial_tf(s,\pm v)|^2\,dv.
\]

The relevant one-dimensional integrals obey

\[
 \int_0^{t_0}\frac{h^2}{(t+h)^3}\,dt\le C,
 \qquad
 \int_0^{t_0}\frac{t h^2}{(t+h)^3}\,dt\le Ch.
\]

Bounded tubular Jacobians therefore show

\[
 \int\frac{h^2}{(d(x)+h)^3}|f(x)|^2\,dx
 \le C\|\operatorname{Tr}_Sf\|_2^2
 +Ch\|\nabla f\|_2^2+Ch^2\|f\|_2^2.
\tag{IV.14}
\]

Outside the fixed tubular neighborhood the weight is at most \(Ch^2\).

### The point singularities

A cutoff supported in a ball of radius \(2R_0h\), translated Hardy, and Cauchy--Schwarz give

\[
 \int_{|x-R_j|<R_0h}\frac{|f(x)|^2}{|x-R_j|}\,dx
 \le C\left[
 h^{-1}\int_{|x-R_j|<2R_0h}|f|^2
 +h\int_{|x-R_j|<2R_0h}|\nabla f|^2\right].
\tag{IV.15}
\]

The enlarged balls have bounded overlap. Their union lies within a tubular layer of thickness \(Ch\), and the same fundamental-theorem estimate gives

\[
 h^{-1}\int_{d(x)<Ch}|f|^2
 \le C\|\operatorname{Tr}_Sf\|_2^2+Ch\|\nabla f\|_2^2.
\]

Summing (IV.15) proves the contribution required in (IV.13). This estimate holds for arbitrary functions near every nucleus; it is precisely the control that prevents an unaccounted low-energy nuclear-core sector.

All these arguments first apply to smooth functions and extend to \(H^1\) by the stated Hardy and trace bounds. Spinor functions are handled by summing their components.

## 7. The capacitary barrier absorbs the surface trace

The exterior linear lower bound (IV.2) yields a stronger estimate than the ordinary infinitesimal trace inequality:

\[
 \|\operatorname{Tr}_Sf\|_2^2\le C M^{-1/3}q_M[f].
\tag{IV.16}
\]

For a direct proof, average the fundamental-theorem estimate over exterior normal coordinates \(t\in[\ell,2\ell]\). It gives

\[
 \|\operatorname{Tr}_Sf\|_2^2
 \le C\left[
 \ell\|\nabla f\|_2^2
 +\ell^{-1}\int_{\ell<t<2\ell}|f|^2\right].
\]

On this layer \(b\ge c \ell\), so the second term is bounded by \(C/(M \ell^2)\) times the potential term in \(q_M\). Taking \(\ell=M^{-1/3}\), within the fixed tubular radius for large \(M\), proves (IV.16).

Combining (IV.13) and (IV.16), there are numbers \(\epsilon_k\to 0\) and \(\zeta_k\to 0\) such that

\[
 \left|\int(V_k-M_ku)|f|^2\right|
 \le\epsilon_k q_{M_k}[f]+\zeta_k\|f\|_2^2,
\tag{IV.17}
\]

with the quantitative choices

\[
 \epsilon_k=C(M_k^{-1/3}+M_k^{-1/2}),
 \qquad \zeta_k=\eta_k+CM_k^{-1}.
\]

Let \(\widetilde q_k\) be the one-body form of the unit-nucleus system after the common scalar shift:

\[
 \widetilde q_k[f]=\frac12\|\nabla f\|_2^2+M_k\|f\|_2^2-\int V_k|f|^2.
\]

Then (IV.17) is equivalently the two-sided, full-form-domain estimate

\[
 (1-\epsilon_k)q_{M_k}-\zeta_k I
 \le \widetilde q_k\le
 (1+\epsilon_k)q_{M_k}+\zeta_k I.
\tag{IV.18}
\]

In particular, \(\widetilde q_k\ge (1-\epsilon_k) T - \zeta_k I\), despite the singular attraction at each point nucleus. The bound is uniform while the total nuclear charge tends to infinity. A fixed-total-charge coercivity bound, whose constant would grow with that charge, is not being substituted here.

---

# Part V. Convergence of the complete minima with growing total charge

Use \(q_{M_k}\), \(\widetilde q_k\), \(\epsilon_k\), and \(\zeta_k\) from Part IV. The form estimate is now established; the statements below have no unproved cubature hypothesis. Write \(\varepsilon_k=\epsilon_k\) in this part. All one-particle form estimates extend to spinors by summing over their components.

## 1. Stability of the full Müller minimum

### Theorem V.1

Use the full form estimate (IV.17), proved in Part IV, with \(\varepsilon_k,\zeta_k\to0\). Then

\[
E_M(N,q;V_k)+M_kN\longrightarrow E_{M,G}^D.
\tag{V.1}
\]

The continuous capacitary convergence used here is

\[
E_M(N,q;M_ku)+M_kN\longrightarrow E_{M,G}^D
\tag{V.2}
\]

and is proved in Section 3 of this part.

### Proof

Put

\[
Q_k(\gamma)=\operatorname{Tr}(q_{M_k}\gamma),\qquad
F_k(\gamma)=Q_k(\gamma)+D(\rho_\gamma)-X(\sqrt\gamma),
\]

\[
\widetilde F_k(\gamma)=\operatorname{Tr}(\widetilde q_k\gamma)
+D(\rho_\gamma)-X(\sqrt\gamma).
\]

By applying (IV.17) to natural orbitals and summing with their occupations,

\[
|\widetilde F_k(\gamma)-F_k(\gamma)|
\le\varepsilon_kQ_k(\gamma)+\zeta_kN.
\tag{V.3}
\]

The precise hydrogen estimate is

\[
T(\gamma)-aX(\sqrt\gamma)\ge-\frac{a^2N}{8},\qquad
X(\sqrt\gamma)\le\sqrt{\frac{NT(\gamma)}2}.
\tag{V.4}
\]

Since \(T(\gamma)\le Q_k(\gamma)\) and \(D\ge0\), (V.3)--(V.4) imply

\[
\widetilde F_k(\gamma)
\ge(1-\varepsilon_k)Q_k(\gamma)
-\sqrt{\frac{NQ_k(\gamma)}2}-\zeta_kN.
\tag{V.5}
\]

A fixed finite-energy Dirichlet density matrix on \(G\), zero-extended, has \(Q_k=T\), independent of \(k\). It gives a uniform upper bound for both infima by (V.3). For large \(k\), take \(\varepsilon_k\le1/2\) and \(\zeta_k\le1\). Equation (V.5) then gives a uniform bound

\[
Q_k(\gamma_k)\le C_*
\tag{V.6}
\]

for all approximate minimizers whose error is at most one. The unperturbed near minimizers satisfy the same bound, using \(F_k\ge Q_k-\sqrt{NQ_k/2}\). The constant depends on the fixed domain, \(N\), and a fixed trial matrix, but not on \(K_k\), \(M_k\), or the individual nuclear positions.

Evaluate (V.3) first on approximate minimizers of \(F_k\) and then on approximate minimizers of \(\widetilde F_k\). Let their approximation errors tend to zero. This yields

\[
\left|\inf\widetilde F_k-\inf F_k\right|
\le C_*\varepsilon_k+N\zeta_k\longrightarrow0.
\tag{V.7}
\]

The two infima are respectively \(E_M(N,q;V_k)+M_kN\) and \(E_M(N,q;M_ku)+M_kN\). Combining (V.7) with (V.2) proves (V.1). This argument controls the entire continuum admissible class, including occupation far from \(G\) and near individual nuclear singularities.

## 2. Stability of the exact quantum minimum

The same argument gives

\[
E_Q(N,q;V_k)+M_kN\longrightarrow E_{Q,G}^D.
\tag{V.8}
\]

Indeed, the one-body density matrix of every normalized \(N\)-body form-domain state has trace \(N\). Its expectation of the perturbation obeys (IV.17) after summation over particles. Let \(Q_k(\Psi)\) denote the sum of the expectations of \(q_{M_k}\). Positivity of the exact pair repulsion gives

\[
\langle\widetilde H_k\rangle_\Psi
\ge(1-\varepsilon_k)Q_k(\Psi)-\zeta_kN.
\]

A fixed smooth Dirichlet trial state gives a uniform upper bound. Thus all approximate minimizers have bounded \(Q_k\), and the two exact shifted infima differ by \(o(1)\). Capacitary convergence of the unperturbed exact minimum gives (V.8).

Only the exact variational upper bound is needed to retain a counterexample: one can instead evaluate the point-nucleus Hamiltonian on a fixed Dirichlet trial state and combine it with the Müller lower bound. The full convergence statement above is valid under the same hypothesis.

## 3. Why the unperturbed capacitary limits used above hold

Both shifted energies are increasing in \(M\) and bounded above by their Dirichlet values. For Müller near minimizers,

\[
F_M\ge Q_M-\sqrt{NQ_M/2}
\]

gives uniform \(Q_M\), hence uniform kinetic energy and \(M\int b\rho\le C\). For the exact model all shifted terms are nonnegative and the same bounds are immediate. Because \(b\ge1/2\) outside one fixed large ball, these bounds give spatial tightness; because \(b>0\) everywhere outside \(\overline G\), limits vanish there.

Bounded kinetic energy and tightness imply trace-norm precompactness of positive one-body matrices of fixed trace. A direct proof uses a smooth spatial cutoff followed by finite-rank Dirichlet spectral compression in a containing box. The spatial cutoff error is at most \(2\sqrt{N\operatorname{Tr}((1-\chi^2)\gamma)}\); the localized spectral tail is controlled by kinetic energy divided by the next Dirichlet eigenvalue. The remaining matrix set is finite-dimensional and bounded. The finitely many initial terms of a selected sequence can be controlled by enlarging the cutoff ball separately, so the tail estimate supplies genuine tightness. Trace-norm convergence then gives \(0\le\gamma\le1\) and \(\operatorname{Tr}\gamma=N\); weak operator convergence alone would not justify the latter conclusion.

For a trace-norm convergent subsequence, Powers--Størmer gives Hilbert--Schmidt convergence of the square roots. Their first-variable gradients are uniformly bounded because

\[
\|\nabla_x\sqrt\gamma\|_{\mathrm{HS}}^2=2T(\gamma).
\]

Translated Hardy yields

\[
|X(S)-X(R)|
\le\|S-R\|_{\mathrm{HS}}\|\nabla_x(S+R)\|_{\mathrm{HS}},
\]

so exchange converges. The kinetic term is lower semicontinuous. Hartree converges by density convergence in \(L^1\), the uniform Hoffmann--Ostenhof \(L^3\) bound, interpolation to \(L^{6/5}\), and Hardy--Littlewood--Sobolev. The limiting matrix has the full trace and belongs to the Dirichlet form domain by the zero-extension characterization. These facts prove the Müller lower limit and therefore (V.2).

For the exact problem, Rellich compactness and tightness give strong many-body \(L^2\) convergence, preserving norm and antisymmetry. Kinetic energy and positive Coulomb repulsion are lower semicontinuous. The limiting state is Dirichlet on \(G^N\). This proves the corresponding exact convergence.

---

# Part VI. Selection of a finite counterexample

Let the fixed smooth region selected in Part III have gap

\[
\Delta_G=E_{\mathrm M,G}^{D}-E_{\mathrm Q,G}^{D}>0.
\]

Parts IV and V give distinct unit nuclei and

\[
E_{\mathrm M}(3,2;V_k)+3M_k
\longrightarrow E_{\mathrm M,G}^{D},
\qquad
E_{\mathrm Q}(3,2;V_k)+3M_k
\longrightarrow E_{\mathrm Q,G}^{D}.
\]

Choose one sufficiently large finite index \(k\) so that each convergence error is less than \(\Delta_G/4\). Also choose it large enough that every patch count is positive and \(K_k>3\); this is possible because

\[
K_k=4\sum_l n_{l,k}
=M_k\nu(\partial G)+o(1)\longrightarrow\infty.
\]

Subtracting the shifted energies at this fixed index proves

\[
E_{\mathrm M}(3,2;V_k)-E_{\mathrm Q}(3,2;V_k)
>\frac{\Delta_G}{2}>0.
\tag{VI.1}
\]

All charges in this selected finite potential are one. The nuclear positions are distinct by the geometric separation in Part IV. Since the index is finite, the common nuclear repulsion

\[
\sum_{i<j}\frac1{|R_{i,k}-R_{j,k}|}
\]

is finite. Adding it to both sides leaves (VI.1) unchanged. This proves the main theorem.

The proof does not require either variational minimum to be attained. All comparisons and convergence statements have been established for infima, using approximate minimizers where needed.

## Rational nuclear positions and stability

The strict inequality persists in a sufficiently small neighborhood of the selected finite configuration. In particular, its positions can all be taken in \(\mathbb Q^3\).

To prove this additional assertion, keep the finite number \(K\) and all charges fixed at one, and move each nucleus by at most \(\delta\). Choose one sufficiently large ball containing every original and perturbed nucleus with a fixed margin. On this ball, translations of the locally integrable Coulomb kernel are continuous in \(L^{3/2}\). Outside the same ball, the elementary kernel difference bound gives uniform convergence to zero. Thus

\[
\|V_\delta-V\|_{L^{3/2}+L^\infty}\longrightarrow0.
\tag{VI.2}
\]

For clarity, the inside and outside estimates use the same ball; no intermediate annulus is omitted.

For fixed \(N\) and \(K\), hydrogen and Cauchy–Schwarz bounds give

\[
\int V_\delta\rho_\gamma\le K\sqrt{2NT(\gamma)},
\qquad
X(\sqrt\gamma)\le\sqrt{\frac{NT(\gamma)}2}.
\]

Consequently the Müller functional is bounded below uniformly in these perturbations by

\[
T(\gamma)
-\left(K\sqrt{2N}+\sqrt{\frac N2}\right)\sqrt{T(\gamma)}.
\]

Fixed finite-energy trials provide uniform upper bounds. All near minimizers therefore have uniformly bounded kinetic energy. The exact problem has the same conclusion, using positivity of its repulsion and omitting the exchange term. Hoffmann–Ostenhof and Sobolev then imply uniform \(L^3\) density bounds. From (VI.2),

\[
\left|\int(V_\delta-V)\rho\right|
\le\|V_\delta-V\|_{L^{3/2}+L^\infty}
\max\{\|\rho\|_3,\|\rho\|_1\},
\]

where the sum-space norm is defined by the infimum over decompositions. Evaluation on near minimizers in both directions proves continuity of both energy infima. Select distinct rational approximations close enough to retain (VI.1); the positive minimum nuclear separation permits this without collisions.

This corollary is a density and continuity argument. It does not produce a numerical coordinate table or a practically bounded nuclear count.

---

# Appendix A. A direct full-gradient certificate

This computation verifies the supporting-plane step independently of an assumption that a minimizer has the label or spin symmetry.

Write

\[
R=\begin{pmatrix}p&t\\t&b\end{pmatrix},\quad
s=\sqrt{pb-t^2},\quad D=1+2s,\quad p+b=1.
\]

At \(\gamma_*=(R/2)\otimes I_6\),

\[
\sqrt{\gamma_*}=\frac{R+sI_2}{\sqrt{2D}}\otimes I_6.
\]

Let \(P_A\) be the site projection. Since

\[
Q(\gamma)=\operatorname{Tr}(P_A\gamma)
-\operatorname{Tr}(P_A\sqrt\gamma P_A\sqrt\gamma),
\]

the derivative of the square root, determined by its Sylvester equation, gives a full gradient \(G_Q\otimes I_6\), where

\[
(R+sI_2)G_Q+G_Q(R+sI_2)
=
\begin{pmatrix}0&t\\t&0\end{pmatrix}.
\]

The unique solution is

\[
G_Q=
\begin{pmatrix}
-\dfrac{t^2(b+s)}{sD^2}
&
\dfrac{t}{D}+\dfrac{t^3}{sD^2}
\\[6pt]
\dfrac{t}{D}+\dfrac{t^3}{sD^2}
&
-\dfrac{t^2(p+s)}{sD^2}
\end{pmatrix}.
\]

Uniqueness follows because \(R+sI_2\) is positive definite; the corresponding Sylvester operator is invertible. The tensor identity therefore specifies the derivative in every Hermitian matrix direction, including directions mixing different labels and spins.

On the fixed-trace hyperplane, divide the interaction gradient by \(\kappa\) and use the representative

\[
G_W=\begin{pmatrix}-3b&0\\0&-3p\end{pmatrix}+G_Q.
\]

For the chosen one-particle matrix,

\[
\frac{h_*}{\kappa}
=
\begin{pmatrix}-d_*&-\tau_*\\-\tau_*&d_*\end{pmatrix}\otimes I_6,
\]

the following exact identity holds:

\[
G_W+
\begin{pmatrix}-d_*&-\tau_*\\-\tau_*&d_*\end{pmatrix}
=
\left(-\frac32-\frac{t^2}{2sD}\right)I_2.
\]

The scalar on the right disappears in every fixed-trace variation. Convexity then proves global minimality, not just stationarity.

The companion program, muller_unit_charge_certificate.py, reconstructs the normalized three-particle coefficient vector, its marginals, the square root, this Sylvester equation, the entire supporting-gradient identity, and the exact trial-energy gap. The expanded program passed all 52 checks using exact SymPy arithmetic. In addition to the 23 finite-model checks, it verifies 16 tensor-product Gauss moments, two boundary-layer integrals, the explicit thin-layer constants and gap, and the equal-area rectangle identities. The reported decimals are diagnostics only:

\[
d_*=0.5313520364376707530971143\ldots,
\]

\[
\tau_*=0.1897261022405054571031036\ldots,
\]

\[
\delta=-0.01927866463904877784510587\ldots.
\]

The gap bound uses only

\[
\sqrt{410}<21,\qquad
\delta<
-\frac{4992}{293425}
<
-\frac1{60}.
\]

The program does not certify spectral convergence, capacitary potential theory, the full form-domain quadrature estimate, or the continuum limits. Those steps are analytic proofs in the body of the manuscript.

# Appendix B. Primary sources and the GitHub/AI audit

## B.1. Classical and original mathematical sources

**[FLSS]** R. L. Frank, E. H. Lieb, R. Seiringer, H. Siedentop, *Müller's Exchange-Correlation Energy in Density-Matrix-Functional Theory*, Physical Review A 76, 052517 (2007); corrected arXiv version 3, September 29, 2009.

- [Original arXiv record](https://arxiv.org/abs/0705.1587)
- [Full original manuscript](https://arxiv.org/pdf/0705.1587)
- [Journal DOI](https://doi.org/10.1103/PhysRevA.76.052517)

The Hamiltonian definition permits positive nuclear charges and physical spin. Open Problem 2 asks whether the original Müller minimum is at most the exact ground energy; Section V gives the two-electron case. The unit-charge, three-electron theorem here addresses that same minimum-energy comparison and does not add a correction to the Müller functional.

**[S]** R. Seiringer, *On the failure of subadditivity of the Wigner–Yanase entropy*, arXiv:0704.1435 (2007).

- [Original manuscript](https://arxiv.org/pdf/0704.1435)

The coefficient witness \(2,4,1,0\), normalization \(55\), and marginal \(R\) come from this source. No novelty is claimed for that seed. Its correlation-inequality counterexample is distinct from a comparison of the two fully minimized Coulomb energies. The supporting-plane argument, spatial realization, nonlinear truncation, and unit-nucleus transfer supply that additional chain in the present manuscript.

**[WY]** E. P. Wigner and M. M. Yanase, *Information Contents of Distributions*, Proceedings of the National Academy of Sciences 49, 910–918 (1963).

- [Primary full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC300031/)
- [DOI](https://doi.org/10.1073/pnas.49.6.910)

The convexity of skew information is also explicitly recalled in [S] and [FLSS].

**[PS]** R. T. Powers and E. Størmer, *Free states of the canonical anticommutation relations*, Communications in Mathematical Physics 16, 1–33 (1970).

- [Publisher record](https://link.springer.com/article/10.1007/BF01645492)

This supplies the classical square-root trace inequality used in Parts II and V.

**[T]** M. E. Taylor, *Brownian Motion and Potential Theory*, Chapter 11, Section 6.

- [Author-hosted chapter](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/chap11.pdf)

The positive capacitary measure and Newtonian-potential representation are standard inputs. The nonlinear energy convergence and the unit-charge surface approximation used here are proved in Parts IV and V.

**[C1]** S. S. Cairns, *A Simple Triangulation Method for Smooth Manifolds* (1961), especially page 390, item (E).

- [Original paper](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cairns2.pdf)

**[C2]** S. S. Cairns, *The Triangulation Problem and Its Role in Analysis* (1946), especially Section 10(B), together with its nondegenerate closed-simplex parameterizations.

- [Original paper](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cairns3.pdf)

Only one finite smooth triangulation of a fixed compact surface is needed. Subdivision into quadrilaterals is given explicitly in Part IV; neither spherical topology nor uniform estimates over degenerating surfaces are assumed.

## B.2. Recent arXiv manuscript

**[Si26]** H. Siedentop, *Two correlation scales in homogeneous density-matrix functionals: the Müller logarithm and the sharp Csányi–Arias asymptotics*, arXiv:2611.18018v1, November 13, 2026.

- [arXiv record](https://arxiv.org/abs/2611.18018)
- [Original HTML manuscript](https://arxiv.org/html/2611.18018v1)

The manuscript establishes results for homogeneous density-matrix functionals. Its Section 10.2 labels the relevant comparison with the exact quantum high-density benchmark as conditional and does not claim the conjecture for arbitrary atoms or molecules. Its header acknowledges assistance by ChatGPT and Gemini and assigns responsibility for the proofs to its named author. We treat it as an author-attributed arXiv manuscript, not as an institutional theorem or an external verification of this proof. None of its theorems is used here. The present nonhomogeneous, fixed-three-electron construction makes no assertion about that homogeneous asymptotic regime.

## B.3. OpenAI GitHub manuscript and actual inspected source

The related original manuscript is *QMA-hardness of continuum Coulomb energy with unit nuclear charges*, September 24, 2026, in the openai/math repository.

- [Original manuscript directory](https://github.com/openai/math/tree/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026)
- [Original TeX sections](https://github.com/openai/math/tree/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/build/sections)
- [Repository overview](https://github.com/openai/math/blob/main/overview.tex)

The original TeX files were fetched directly. Their inspected Git blob identifiers are:

| File | Git blob SHA |
|---|---|
| density.tex | e9ab38054c774d73e02b038eb489a41dcbd8a31e |
| wells.tex | 3a2037d9fe2422ae8dd38319712799c8eb0ab717 |
| nuclei.tex | 176745f3781dcfbc4eb55ca7a59830a64afd0970 |
| many-body.tex | 14004fe6db0989199813145c7311cf727fb5f320 |

The inspected unit-nucleus proposition transports degree-three cubature of a three-dimensional positive volume density. In its dilated coordinates, it uses masses \(1/\lambda\), an arbitrary-state form error of order \(\lambda^{-2/3}\), and a compressed-space error of order \(\lambda^{-4/3}\). Its well and many-body arguments have specified geometries and hypotheses. They do not state an arbitrary-capacitary-surface replacement or a nonlinear Müller truncation theorem.

This comparison informed the need to distinguish ordinary form errors from low-band errors. Parts II and IV prove the estimates needed here independently. The final theorem therefore does not depend on the correctness, peer-review status, or formal verification of that GitHub manuscript.

The additional inspected Lean source at repository snapshot

\[
\texttt{231fff3d84657fd4e36282e32c099d048bbe6b68}
\]

included the following paths:

- lean/OAI/MathematicalPhysics/ContinuumCoulomb/OneParticle/GridNuclei.lean
- lean/OAI/MathematicalPhysics/ContinuumCoulomb/Nuclei/DensitySynthesis.lean

The first defines unit nuclei from an injective transported volume grid and a manufactured splitting identity. The second supplies a positive-volume-density potential identity with compact support and bounded-Laplacian hypotheses. These sources were read for their statements and assumptions; they were not recompiled or independently kernel-checked in this work.

**Source status:** original GitHub mathematical manuscript and code associated with OpenAI; no journal acceptance or completed session-level formal verification is inferred.

## B.4. Search scope, unrelated same-name results, and attribution

The searches used original papers, indexed GitHub queries, and repository code searches. Terms included Müller, Muller, Mueller, Coulomb, functional, energy, lower bound, unit nuclei, capacitary, and positive point, with additional searches scoped to openai/math and Anthropic mathematical repositories. No additional applicable theorem from Anthropic was used. This records the actual search scope; it is not a claim to have exhausted every repository.

The inspected OpenAI file lean/ComparatorChallenges/CoulombCounterexample.lean concerns three-marginal Monge–Kantorovich Coulomb transport. In that particular comparator file the displayed theorem ends with a placeholder, so the file itself is a challenge specification. It is unrelated to the Müller energy comparison. This observation makes no assertion about a different implementation elsewhere in the repository.

The present work claims the conclusion of its analytic proof, with the hypotheses and final system class stated above. A finite literature search does not establish historical priority. The mathematical conclusion is a nonneutral unit-nucleus existence counterexample; no assertion about one nucleus, prescribed small nuclear count, or a fully enumerated numerical molecule follows from the construction.

# Appendix C. AI assistance

ChatGPT was used to assist the derivations.
