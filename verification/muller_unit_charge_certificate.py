"""Exact checks for the finite model and the unit-charge cubature construction.

Run with Python 3 and SymPy.  This is an algebraic verification, not a
proof-assistant formalization of the analytic domain/limit arguments.
The latter are supplied separately in the accompanying proof manuscript.
"""

from itertools import product
import json
import sympy as sp


def mat_zero(m):
    return all(sp.simplify(x) == 0 for x in m)


bits = list(product(range(2), repeat=3))
coeff = {b: (2, 4, 1, 0)[sum(b)] for b in bits}
norm = sum(c*c for c in coeff.values())
R = sp.Matrix(2, 2, lambda i, j: sp.Rational(
    sum(coeff[i, k, l]*coeff[j, k, l]
        for k, l in product(range(2), repeat=2)), norm))
B = sp.Matrix(2, 2, lambda i, j: sp.Rational(
    sum(coeff[i, j, k]**2 for k in range(2)), norm))
p, q, t = R[0, 0], R[1, 1], R[0, 1]
s = sp.sqrt(R.det())
den = 1 + 2*s
root_numerator = R + s*sp.eye(2)
root_R = root_numerator/sp.sqrt(den)
d = (p-q)*(3 + t*t/(s*den**2))/2
tau = t/den + t**3/(s*den**2)
h = sp.Matrix([[-d, -tau], [-tau, d]])

# Q(gamma) = ||(sqrt(gamma))_AB||_HS**2.
# Its full gradient is GQ tensor the identity on all six label/spin modes.
# The displayed Sylvester equation determines GQ uniquely, without restricting
# admissible perturbations to a tensor-product ansatz.
GQ = sp.Matrix([
    [-t*t*(q+s)/(s*den**2), tau],
    [tau, -t*t*(p+s)/(s*den**2)],
])
GW = sp.diag(-3*q, -3*p) + GQ
chemical = -sp.Rational(3, 2)-t*t/(2*s*den)

# Set U = 1 and V = 0 for the algebra.  For general U >= V >= 0,
# all nonconstant energies and the strict gap are multiplied by kappa = U-V;
# the same scalar 3U occurs in the exact and Mueller interactions.
mueller_interaction = 3-9*p*q+3*t*t/den
onebody = 3*sp.trace(h*R)
mueller_minimum = onebody+mueller_interaction

# Spin-up sector with exactly one electron per spatial layer.
# The canonical creation-operator order is layer 1, then 2, then 3.
H = sp.zeros(8)
for i, b in enumerate(bits):
    nA = 3-sum(b)
    nB = sum(b)
    H[i, i] = sum(h[b[j], b[j]] for j in range(3)) + 3-nA*nB
    for j in range(3):
        changed = list(b)
        changed[j] = 1-changed[j]
        H[bits.index(tuple(changed)), i] = h[1-b[j], b[j]]
psi = sp.Matrix([coeff[b] for b in bits])/sp.sqrt(norm)
trial_energy = (psi.T*H*psi)[0]
delta = sp.Rational(384, 3025)-sp.Rational(768, 55)/(55+2*sp.sqrt(410))

# Since sqrt(410) < 21, this rational number is a strict upper bound on delta.
delta_upper = sp.Rational(384, 3025)-sp.Rational(768, 55*97)

checks = {
    "state_norm_55": norm == 55,
    "state_unit_norm": (psi.T*psi)[0] == 1,
    "one_particle_marginal": R == sp.Matrix([[37, 16], [16, 18]])/55,
    "two_particle_diagonal": B == sp.Matrix([[20, 17], [17, 1]])/55,
    "marginal_trace": R.trace() == 1,
    "marginal_determinant": R.det() == sp.Rational(410, 3025),
    "marginal_positive": p > 0 and R.det() > 0,
    "marginal_below_identity": 1-p > 0 and (sp.eye(2)-R).det() > 0,
    "physical_spin_gamma_trace": 6*sp.trace(R/2) == 3,
    "physical_spin_gamma_positive": p/2 > 0 and (R/2).det() > 0,
    "physical_spin_gamma_below_identity": 1-p/2 > 0 and (sp.eye(2)-R/2).det() > 0,
    "square_root": mat_zero(root_R*root_R-R),
    "full_gradient_sylvester_equation": mat_zero(
        root_numerator*GQ+GQ*root_numerator-sp.Matrix([[0, t], [t, 0]])),
    "supporting_gradient_all_directions": mat_zero(GW+h-chemical*sp.eye(2)),
    "tunnel_coefficient_positive": sp.simplify(tau) > 0,
    "bias_coefficient_positive": sp.simplify(d) > 0,
    "quantum_matrix_symmetric": H == H.T,
    "quantum_onebody_matches_density_matrix": sp.simplify(
        trial_energy-(3-sp.Rational(102, 55))-onebody) == 0,
    "strict_gap_formula": sp.simplify(trial_energy-mueller_minimum-delta) == 0,
    "sqrt410_less_than21": 410 < 21**2,
    "rational_upper_bound": delta_upper == -sp.Rational(4992, 293425),
    "gap_below_minus_one_over60": delta_upper < -sp.Rational(1, 60),
    "finite_model_robustness_budget": 9*sp.Rational(1, 1080) == sp.Rational(1, 120),
}

# Equal weights and exact moments: a cell carrying charge 4 is represented
# by four nodes of charge 1.  These nodes integrate all polynomials of
# coordinate degree at most three exactly after affine rescaling.
x, y = sp.symbols("x y", real=True)
nodes = (-1/sp.sqrt(3), 1/sp.sqrt(3))
for px in range(4):
    for py in range(4):
        atomic = sum(nx**px*ny**py for nx in nodes for ny in nodes)
        continuous = sp.integrate(x**px, (x, -1, 1))*sp.integrate(y**py, (y, -1, 1))
        checks[f"unit_cubature_moment_{px}_{py}"] = sp.simplify(atomic-continuous) == 0

# The one-dimensional integrals behind the boundary quadratic-form bound.
rr, hh = sp.symbols("rr hh", positive=True)
checks["boundary_kernel_total_mass"] = sp.integrate(hh**2/(rr+hh)**3, (rr, 0, sp.oo)) == sp.Rational(1, 2)
checks["boundary_kernel_first_moment"] = sp.integrate(hh**2*rr/(rr+hh)**3, (rr, 0, sp.oo)) == hh/2

# An explicit thin-layer choice.  The analytic kernel estimate gives
# eta <= (9*pi/2)*(2*eps+w), and kappa >= 1/sqrt(2)-1/3 > 11/30.
# Use pi < 22/7 and 1/sqrt(2) > 7/10 to certify a rational margin.
layer_eps, layer_w = sp.Rational(1, 10**5), sp.Rational(1, 10**6)
eta_bound = sp.Rational(9, 2)*sp.Rational(22, 7)*(2*layer_eps+layer_w)
kappa_lower = sp.Rational(7, 10)-sp.Rational(1, 3)
checks["layer_width_separation"] = 0 < layer_w < layer_eps/4
checks["kappa_rational_bound"] = sp.Rational(7, 10)**2 < sp.Rational(1, 2)
checks["explicit_layer_robustness"] = eta_bound < kappa_lower/1080

plane_density_norm = 16*sp.integrate(sp.sin(sp.pi*x)**4, (x, 0, 1))**2
checks["plane_density_L2_squared"] = plane_density_norm == sp.Rational(9, 4)
radial_kernel_mass = sp.integrate(2*sp.pi*(1-rr/sp.sqrt(rr**2+hh**2)), (rr, 0, sp.oo))
checks["thin_layer_kernel_mass"] = sp.simplify(radial_kernel_mass-2*sp.pi*hh) == 0
finite_gap_lower = kappa_lower/60-9*eta_bound
checks["explicit_effective_gap"] = finite_gap_lower == sp.Rational(30943, 9*10**6)
checks["effective_gap_above_one_over300"] = finite_gap_lower > sp.Rational(1, 300)


# General equal-area row tiling algebra.  Integer variables represent
# k rows, q or q+1 cells per row, and r rows of the longer type.
krow, nbase, nextra = sp.symbols("krow nbase nextra", positive=True)
ntotal = krow*nbase+nextra
checks["tiling_total_cell_count"] = sp.expand(nextra*(nbase+1)+(krow-nextra)*nbase-ntotal) == 0
checks["tiling_total_height"] = sp.simplify(nextra*(nbase+1)/ntotal+(krow-nextra)*nbase/ntotal-1) == 0
checks["tiling_short_cell_area"] = sp.simplify((nbase/ntotal)*(1/nbase)-1/ntotal) == 0
checks["tiling_long_cell_area"] = sp.simplify(((nbase+1)/ntotal)*(1/(nbase+1))-1/ntotal) == 0

checks = {name: bool(passed) for name, passed in checks.items()}
if not all(checks.values()):
    raise AssertionError([name for name, passed in checks.items() if not passed])

print(json.dumps({
    "status": "PASS",
    "checks_passed": len(checks),
    "checks": checks,
    "d_diagnostic": str(sp.N(d, 25)),
    "tau_diagnostic": str(sp.N(tau, 25)),
    "delta_diagnostic": str(sp.N(delta, 25)),
    "mueller_minimum_U1_V0": str(sp.N(mueller_minimum, 25)),
    "trial_energy_U1_V0": str(sp.N(trial_energy, 25)),
    "certified_gap": "trial_energy - mueller_minimum < -(U-V)/60",
    "unit_cubature_charges": [1, 1, 1, 1],
    "explicit_layer_eta_upper": str(eta_bound),
    "explicit_effective_gap_lower": str(finite_gap_lower),
    "scope": "Exact finite-model and cubature identities; continuum and limiting arguments are analytic proofs.",
}, indent=2))
