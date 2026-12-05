#!/usr/bin/env python3
"""Independent finite-model audit; no imports from a manuscript certificate.

Exact arithmetic checks reconstruct the witness and the gradient. Floating-point
checks construct all C(12, 3)=220 fermionic basis states in site-major order,
diagonalize the complete Hamiltonian, and compare its spectrum with a separate
pseudospin reduction. The reported numerical results are diagnostics, not proofs.
"""

from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import solve_sylvester


Q = sp.Rational
p, b, t = Q(37, 55), Q(18, 55), Q(16, 55)
s = sp.sqrt(p * b - t * t)
D = 1 + 2 * s
f = t * t / D
d = (p - b) * (3 + t * t / (s * D * D)) / 2
tau = t / D + t**3 / (s * D * D)
R = sp.Matrix([[p, t], [t, b]])
exact_checks = []


def exact(name, value):
    value = sp.simplify(value)
    if value != 0:
        raise AssertionError((name, value))
    exact_checks.append(name)


# Reconstruct every amplitude from the verbal rule, in flavor order.
amplitudes = {}
for bits in product((0, 1), repeat=3):
    n_a = bits.count(0)
    amplitudes[bits] = sp.Integer({3: 2, 2: 4, 1: 1, 0: 0}[n_a]) / sp.sqrt(55)
exact("witness normalization", sum(c * c for c in amplitudes.values()) - 1)
marginals = []
for flavor in range(3):
    M = sp.zeros(2)
    other = [k for k in range(3) if k != flavor]
    for x, y in product((0, 1), repeat=2):
        for rest in product((0, 1), repeat=2):
            left, right = [None] * 3, [None] * 3
            left[flavor], right[flavor] = x, y
            for k, bit in zip(other, rest):
                left[k] = right[k] = bit
            M[x, y] += amplitudes[tuple(left)] * amplitudes[tuple(right)]
        exact(f"marginal {flavor} entry {x}{y}", M[x, y] - R[x, y])
    marginals.append(M)

pair_marginal = sp.zeros(4)
pair_basis = list(product((0, 1), repeat=2))
for i, xy in enumerate(pair_basis):
    for j, uv in enumerate(pair_basis):
        pair_marginal[i, j] = sum(
            amplitudes[xy + (z,)] * amplitudes[uv + (z,)] for z in (0, 1)
        )
expected_pair = sp.Matrix([[20, 12, 12, 2], [12, 17, 17, 4],
                           [12, 17, 17, 4], [2, 4, 4, 1]]) / 55
for i in range(4):
    for j in range(4):
        exact(f"pair marginal entry {i}{j}", pair_marginal[i, j] - expected_pair[i, j])

mean_na = sum(bits.count(0) * c * c for bits, c in amplitudes.items())
mean_na2 = sum(bits.count(0)**2 * c * c for bits, c in amplitudes.items())
mean_nanb = sum(bits.count(0) * bits.count(1) * c * c
                for bits, c in amplitudes.items())
var_na = sp.simplify(mean_na2 - mean_na * mean_na)
cov_pair = sp.simplify(pair_marginal[0, 0] - p * p)
delta = sp.simplify(var_na - 3 * f)
exact("mean NA", mean_na - 3 * p)
exact("mean NA squared", mean_na2 - Q(231, 55))
exact("mean NA NB", mean_nanb - Q(102, 55))
exact("variance", var_na - Q(384, 3025))
exact("pair covariance", cov_pair + Q(269, 3025))
exact("variance decomposition", var_na - 3 * p * b - 6 * cov_pair)
exact("gap from interaction difference", delta - (9 * p * b - mean_nanb - 3 * f))
exact("gap radical", delta - Q(384, 3025) + 768 / (55 * (55 + 2 * sp.sqrt(410))))

# Differentiate a genuinely complex Hermitian two-by-two matrix, then translate
# derivatives in real coordinates to the Hermitian trace-pairing convention.
aa, bb, xx, yy = sp.symbols("aa bb xx yy", real=True)
ss = sp.sqrt(aa * bb - xx * xx - yy * yy)
ff = (xx * xx + yy * yy) / (aa + bb + 2 * ss)
sub = {aa: p, bb: b, xx: t, yy: 0}
G = sp.Matrix([
    [sp.diff(ff, aa).subs(sub),
     (sp.diff(ff, xx) + sp.I * sp.diff(ff, yy)).subs(sub) / 2],
    [(sp.diff(ff, xx) - sp.I * sp.diff(ff, yy)).subs(sub) / 2,
     sp.diff(ff, bb).subs(sub)],
]).applyfunc(sp.simplify)
C = R + s * sp.eye(2)
sylvester_residual = C * G + G * C - sp.Matrix([[0, t], [t, 0]])
for i in range(2):
    for j in range(2):
        exact(f"gradient Sylvester entry {i}{j}", sylvester_residual[i, j])
h2 = sp.Matrix([[-d, -tau], [-tau, d]])
lam = -Q(3, 2) - t*t/(2*s*D)
stationarity = h2 + sp.diag(-3*b, -3*p) + G - lam*sp.eye(2)
for i in range(2):
    for j in range(2):
        exact(f"stationarity entry {i}{j}", stationarity[i, j])

muller_relative = sp.simplify(3 * sp.trace(h2 * R) - 9 * p * b + 3 * f)
witness_relative = sp.simplify(3 * sp.trace(h2 * R) - mean_nanb)
exact("energy gap", witness_relative - muller_relative - delta)
assert (Q(384, 3025) - 768 / (55 * (55 + 2*21))) < -Q(1, 60)


# Direct 12-mode Fock construction, site-major with interleaved physical spins.
# Internal labels are [1up, 1down, 2up, 2down, 3up, 3down].
basis = [sum(1 << i for i in occ) for occ in combinations(range(12), 3)]
index = {mask: k for k, mask in enumerate(basis)}


def annihilate(mask, mode):
    if not (mask >> mode) & 1:
        return None
    sign = -1 if (mask & ((1 << mode) - 1)).bit_count() % 2 else 1
    return mask ^ (1 << mode), sign


def create(mask, mode):
    if (mask >> mode) & 1:
        return None
    sign = -1 if (mask & ((1 << mode) - 1)).bit_count() % 2 else 1
    return mask | (1 << mode), sign


def bilinear(mask, target, source):
    removed = annihilate(mask, source)
    if removed is None:
        return None
    added = create(removed[0], target)
    if added is None:
        return None
    return added[0], removed[1] * added[1]


dn, tn = float(d), float(tau)
h2n = np.array([[-dn, -tn], [-tn, dn]])
h = np.kron(h2n, np.eye(6))
H = np.zeros((220, 220))
na = np.array([(mask & 63).bit_count() for mask in basis])
for column, mask in enumerate(basis):
    H[column, column] = -dn*(2*na[column]-3) - na[column]*(3-na[column])
    for flavor in range(6):
        for target, source in ((flavor, flavor+6), (flavor+6, flavor)):
            moved = bilinear(mask, target, source)
            if moved is not None:
                H[index[moved[0]], column] += -tn * moved[1]
assert np.max(np.abs(H-H.T)) < 1e-14

psi = np.zeros(220)
for sites, amplitude in amplitudes.items():
    modes_in_flavor_order = [6*site+2*flavor for flavor, site in enumerate(sites)]
    mask, sign = 0, 1
    for mode in reversed(modes_in_flavor_order):
        mask, factor = create(mask, mode)
        sign *= factor
    psi[index[mask]] = sign * float(amplitude)
assert abs(psi @ psi - 1) < 1e-14

gamma_fock = np.zeros((12, 12))
for i, j in product(range(12), repeat=2):
    for column, mask in enumerate(basis):
        moved = bilinear(mask, j, i)
        if moved is not None:
            gamma_fock[i, j] += psi[index[moved[0]]] * moved[1] * psi[column]
spin_up_projector = np.diag([1, 0, 1, 0, 1, 0])
gamma_expected = np.kron(np.array(R, dtype=float), spin_up_projector)
gamma_residual = float(np.max(np.abs(gamma_fock-gamma_expected)))
assert gamma_residual < 1e-14
fock_witness_energy = float(psi @ H @ psi)
assert abs(fock_witness_energy-float(witness_relative)) < 1e-13

H32 = np.diag([-3*dn, -2-dn, -2+dn, 3*dn])
for k, element in enumerate([-np.sqrt(3)*tn, -2*tn, -np.sqrt(3)*tn]):
    H32[k, k+1] = H32[k+1, k] = element
H12 = np.array([[-2-dn, -tn], [-tn, -2+dn]])
evals_fock = np.linalg.eigvalsh(H)
evals32 = np.linalg.eigvalsh(H32)
evals12 = np.linalg.eigvalsh(H12)
predicted = np.sort(np.concatenate([np.repeat(evals32, 20), np.repeat(evals12, 70)]))
spectrum_residual = float(np.max(np.abs(evals_fock-predicted)))
assert spectrum_residual < 1e-12


# Generic complex matrices, including all spin/label coherences.
PA, PB = np.diag([1]*6+[0]*6), np.diag([0]*6+[1]*6)
gamma_star = np.kron(np.array(R, dtype=float)/2, np.eye(6))
rng = np.random.default_rng(20371205)


def root(gamma):
    val, vec = np.linalg.eigh(gamma)
    return (vec * np.sqrt(np.maximum(val, 0))) @ vec.conj().T


def energy(gamma):
    S = root(gamma)
    n_a, n_b = np.trace(PA @ gamma).real, np.trace(PB @ gamma).real
    skew = np.sum(np.abs(S[:6, 6:])**2)
    return float(np.trace(h @ gamma).real - n_a*n_b + skew)


def gradient(gamma):
    S = root(gamma)
    rhs = PA @ S @ PB + PB @ S @ PA
    gq = solve_sylvester(S, S, rhs)
    n_a, n_b = np.trace(PA @ gamma).real, np.trace(PB @ gamma).real
    return h - n_b*PA - n_a*PB + gq


def random_density():
    z = rng.normal(size=(12, 12)) + 1j*rng.normal(size=(12, 12))
    u, _ = np.linalg.qr(z)
    eig = rng.uniform(0.15, 0.85, 12)
    eig *= 3/eig.sum()
    assert eig.max() < 1
    return (u*eig) @ u.conj().T


stationarity_numeric = float(np.linalg.norm(gradient(gamma_star)-float(lam)*np.eye(12)))
assert stationarity_numeric < 1e-12
finite_difference_residual = 0.0
random_gaps = []
convexity_slack = []
for trial in range(24):
    z = rng.normal(size=(12, 12)) + 1j*rng.normal(size=(12, 12))
    direction = (z+z.conj().T)/2
    direction -= np.trace(direction).real*np.eye(12)/12
    direction /= np.linalg.norm(direction)
    eps = 1e-5
    derivative = (energy(gamma_star+eps*direction)-energy(gamma_star-eps*direction))/(2*eps)
    finite_difference_residual = max(finite_difference_residual, abs(derivative))
    g1, g2 = random_density(), random_density()
    random_gaps.append(energy(g1)-float(muller_relative))
    alpha = float(rng.uniform(0.1, 0.9))
    convexity_slack.append(alpha*energy(g1)+(1-alpha)*energy(g2)-energy(alpha*g1+(1-alpha)*g2))
assert finite_difference_residual < 1e-8
assert min(random_gaps) > 0
assert min(convexity_slack) > -1e-12


# A short projected-gradient diagnostic starting at a fully complex matrix.
# The analytical supporting plane, not this optimization, proves the minimum.
def project(gamma):
    val, vec = np.linalg.eigh((gamma+gamma.conj().T)/2)
    lo, hi = float(val.min()-1), float(val.max())
    for _ in range(70):
        mid = (lo+hi)/2
        if np.clip(val-mid, 1e-8, 1-1e-8).sum() > 3:
            lo = mid
        else:
            hi = mid
    occ = np.clip(val-(lo+hi)/2, 1e-8, 1-1e-8)
    return (vec*occ) @ vec.conj().T


iterate = random_density()
initial_optimization_energy = energy(iterate)
for iteration in range(1500):
    old_energy = energy(iterate)
    grad = gradient(iterate)
    grad -= np.trace(grad).real*np.eye(12)/12
    step = 0.2
    for backtrack in range(35):
        proposal = project(iterate-step*grad)
        difference = proposal-iterate
        new_energy = energy(proposal)
        majorant = old_energy+np.trace(grad @ difference).real+np.linalg.norm(difference)**2/(2*step)
        if new_energy <= majorant+1e-13:
            break
        step *= 0.5
    iterate = proposal
    if new_energy-float(muller_relative) < 2e-11:
        break
assert energy(iterate)-float(muller_relative) < 1e-8

output = {
    "status": "all independent checks passed",
    "exact_zero_identities": len(exact_checks),
    "fock_dimension": len(basis),
    "convention": "all energies below are (E-3U)/kappa",
    "d": float(d),
    "tau": float(tau),
    "local_marginal_eigenvalues": np.linalg.eigvalsh(np.array(R, dtype=float)).tolist(),
    "muller_minimum": float(muller_relative),
    "witness_energy": fock_witness_energy,
    "witness_gap_E_M_minus_E_trial": -float(delta),
    "exact_ground_energy_numerical": float(evals_fock[0]),
    "ground_gap_E_M_minus_E_Q_numerical": float(muller_relative)-float(evals_fock[0]),
    "j_3_2_sector_eigenvalues": evals32.tolist(),
    "j_1_2_sector_eigenvalues": evals12.tolist(),
    "spectrum_residual": spectrum_residual,
    "fermionic_1rdm_residual": gamma_residual,
    "variance_N_A": float(var_na),
    "one_body_WY_information": float(3*f),
    "pair_covariance": float(cov_pair),
    "stationarity_numeric_residual": stationarity_numeric,
    "complex_trace_zero_finite_difference_residual": finite_difference_residual,
    "minimum_random_trial_gap": min(random_gaps),
    "minimum_random_convexity_slack": min(convexity_slack),
    "complex_projected_gradient_initial_energy": initial_optimization_energy,
    "complex_projected_gradient_final_energy": energy(iterate),
    "complex_projected_gradient_iterations": iteration+1,
    "complex_projected_gradient_gap_to_analytic_minimum": energy(iterate)-float(muller_relative),
    "limitations": "Numerical diagnostics do not certify continuum or nuclear realization steps.",
}
target = Path(__file__).with_name("muller_finite_mechanism_independent_check_round2.json")
target.write_text(json.dumps(output, indent=2)+"\n")
print(json.dumps(output, indent=2))
