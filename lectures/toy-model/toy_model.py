#!/usr/bin/env python3
"""Consistent toy calculation of the modified-Urca emissivity.

Companion code of toy_model_notes.tex (same folder). One Lagrangian (nucleons,
sigma, omega, rho, pion; electrons) supplies

  * the equation of state: relativistic Hartree for sigma, omega, rho plus the
    nonrelativistic static one-pion Fock term,
  * the quasiparticle spectra eps_q(k) and Landau masses,
  * beta-equilibrium npe matter and the direct-Urca threshold,
  * the modified-Urca (neutron branch, electrons) matrix element: one-body weak
    current on the nucleon legs, Born one-boson exchange between quasiparticles,
    virtual-nucleon denominators from the same spectra.

Units: hbar = c = 1, energies and momenta in MeV unless stated. Metric (+,-,-,-).
Isospin limit: one nucleon mass M, one pion mass. Couplings in Heaviside-Lorentz
units (g_HL^2 = 4 pi g_Gauss^2). Equation numbers refer to the notes.

Run from this folder:
    python3 toy_model.py --check      # analytic limits and audits (about 1 min)
    python3 toy_model.py              # tables, CSV and figures used in the notes
"""
from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, fsolve

HERE = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------
# Constants
# ----------------------------------------------------------------------------
HBARC = 197.3269804          # MeV fm
HBAR = 6.582119569e-22       # MeV s
MEV_TO_ERG = 1.602176634e-6
M = 939.0                    # nucleon mass (isospin limit)
M_PI = 138.0                 # pion mass (isospin average)
F2_OVER_4PI = 0.08           # pseudovector piNN coupling f^2/4pi
C_PI = 4 * math.pi * F2_OVER_4PI / M_PI**2   # (f/m_pi)^2 in MeV^-2
M_SIGMA, M_OMEGA, M_RHO = 550.0, 783.0, 770.0   # enter only the residual interaction
G_F = 1.1663788e-11          # MeV^-2
COS_C = 0.974
G_WEAK = G_F * COS_C
G_A = 1.27
J3 = 457 * math.pi**6 / 5040      # direct-Urca energy integral
J5 = 11513 * math.pi**8 / 120960  # modified-Urca energy integral
T9_MEV = 0.08617333262            # k_B * 1e9 K in MeV
N0, E0, JSYM = 0.16, -16.0, 32.0  # fit targets: fm^-3, MeV, MeV
Q_UNIT = MEV_TO_ERG * 1e39 / (HBARC**3 * HBAR)  # MeV^5 -> erg cm^-3 s^-1


def kf(n_fm3):
    """Fermi momentum (MeV) of one species with spin degeneracy 2, n in fm^-3."""
    return HBARC * (3 * math.pi**2 * n_fm3) ** (1 / 3)


def dens(k):
    """Density (MeV^3) of one species with Fermi momentum k (MeV)."""
    return k**3 / (3 * math.pi**2)


# ----------------------------------------------------------------------------
# One-pion Fock term (static, nonrelativistic), Eqs. (fock-F)-(fock-energy)
# ----------------------------------------------------------------------------
def fock_F(k, a, m=M_PI):
    """F(k,a) = int_0^a x ln[((k+x)^2+m^2)/((k-x)^2+m^2)] dx, closed form."""
    k = np.asarray(k, float)
    return (0.5 * (a * a - k * k + m * m) * np.log(((a + k) ** 2 + m * m) / ((a - k) ** 2 + m * m))
            + 2 * a * k - 2 * m * k * (np.arctan((a + k) / m) + np.arctan((a - k) / m)))


def fock_shell(k, a, gprime, m=M_PI):
    """int d^3k'/(2pi)^3 theta(a-k') [q^2/(q^2+m^2) - 3 g'], q = |k-k'|."""
    k = np.maximum(np.asarray(k, float), 1e-6 * max(a, 1.0))
    if a <= 0:
        return np.zeros_like(k)
    return (1 - 3 * gprime) * a**3 / (6 * math.pi**2) - m * m * fock_F(k, a, m) / (8 * math.pi**2 * k)


def sigma_pi(k, kf_same, kf_other, gprime):
    """One-pion Fock self-energy of species q at momentum k (MeV)."""
    return C_PI * (fock_shell(k, kf_same, gprime) + 2 * fock_shell(k, kf_other, gprime))


_GLX, _GLW = leggauss(64)


def eps_pi(kfn, kfp, gprime):
    """One-pion Fock energy density (MeV^4) = sum_q int_{k<kFq} d^3k/(2pi)^3 Sigma_q(k)."""
    total = 0.0
    for a, b in ((kfn, kfp), (kfp, kfn)):
        if a <= 0:
            continue
        k = 0.5 * a * (_GLX + 1)
        total += 0.5 * a * np.sum(_GLW * k**2 * sigma_pi(k, a, b, gprime)) / (2 * math.pi**2)
    return total


def dsigma_pi_dk(k, kf_same, kf_other, gprime, h=1e-3):
    return (sigma_pi(k + h, kf_same, kf_other, gprime) - sigma_pi(k - h, kf_same, kf_other, gprime)) / (2 * h)


# ----------------------------------------------------------------------------
# Relativistic Hartree pieces, Eqs. (rmf-*)
# ----------------------------------------------------------------------------
def kin_energy(k, md):
    """(1/pi^2) int_0^k p^2 sqrt(p^2+md^2) dp for one species (spin 2)."""
    if k <= 0:
        return 0.0
    e = math.hypot(k, md)
    return (k * e * (2 * k * k + md * md) - md**4 * math.log((k + e) / md)) / (8 * math.pi**2)


def scalar_density(k, md):
    if k <= 0:
        return 0.0
    e = math.hypot(k, md)
    return md * (k * e - md * md * math.log((k + e) / md)) / (2 * math.pi**2)


@dataclass(frozen=True)
class Model:
    """Couplings C_s^2 = g_s^2 M^2/m_s^2, etc. (dimensionless)."""
    name: str
    cs2: float
    cv2: float
    cr2: float = 0.0
    pion_fock: bool = True
    gprime: float = 0.0

    @property
    def g_sigma2(self):
        return self.cs2 * M_SIGMA**2 / M**2

    @property
    def g_omega2(self):
        return self.cv2 * M_OMEGA**2 / M**2

    @property
    def g_rho2(self):
        return self.cr2 * M_RHO**2 / M**2


def dirac_mass(model, kfn, kfp):
    """Solve m_D = M - (C_s^2/M^2) n_s (Hartree self-consistency)."""
    def f(md):
        return md - M + model.cs2 / M**2 * (scalar_density(kfn, md) + scalar_density(kfp, md))
    return brentq(f, 1e-3 * M, M)


@dataclass
class State:
    nn: float      # fm^-3
    np_: float
    kfn: float     # MeV
    kfp: float
    md: float
    eps: float     # nucleon energy density, MeV^4 (rest mass included)
    mun: float
    mup: float
    vn: float      # vector (omega + rho) potentials
    vp: float


def nucleon_state(model, nn, np_):
    kfn, kfp = kf(nn), kf(np_)
    nN, nP = dens(kfn), dens(kfp)
    nb = nN + nP
    md = dirac_mass(model, kfn, kfp)
    e = (kin_energy(kfn, md) + kin_energy(kfp, md)
         + M**2 / (2 * model.cs2) * (M - md) ** 2
         + model.cv2 / (2 * M**2) * nb**2
         + model.cr2 / (8 * M**2) * (nN - nP) ** 2)
    vn = model.cv2 / M**2 * nb + model.cr2 / (4 * M**2) * (nN - nP)
    vp = model.cv2 / M**2 * nb - model.cr2 / (4 * M**2) * (nN - nP)
    mun = math.hypot(kfn, md) + vn
    mup = math.hypot(kfp, md) + vp
    if model.pion_fock:
        e += eps_pi(kfn, kfp, model.gprime)
        mun += float(sigma_pi(kfn, kfn, kfp, model.gprime)) if kfn > 0 else 0.0
        mup += float(sigma_pi(kfp, kfp, kfn, model.gprime)) if kfp > 0 else 0.0
    return State(nn, np_, kfn, kfp, md, e, mun, mup, vn, vp)


def energy_per_nucleon(model, nb, yp=0.5):
    s = nucleon_state(model, (1 - yp) * nb, yp * nb)
    return s.eps / (nb * HBARC**3) - M


def pressure(model, nb, yp=0.5):
    s = nucleon_state(model, (1 - yp) * nb, yp * nb)
    return (s.mun * dens(s.kfn) + s.mup * dens(s.kfp) - s.eps) / HBARC**3   # MeV fm^-3


def esym(model, nb, h=0.02):
    """E_sym = (1/2) d^2(E/A)/d delta^2 at delta = 0 (delta = 1 - 2 Y_p)."""
    e = [energy_per_nucleon(model, nb, 0.5 * (1 - d)) for d in (-h, 0.0, h)]
    return 0.5 * (e[0] - 2 * e[1] + e[2]) / h**2


def fit_model(name, pion_fock=True, gprime=0.0):
    """Fit C_s^2, C_v^2 to (n0, E0) in symmetric matter and C_rho^2 to J."""
    def eqs(x):
        mdl = Model(name, x[0], x[1], 0.0, pion_fock, gprime)
        return [energy_per_nucleon(mdl, N0) - E0, pressure(mdl, N0)]
    cs2, cv2 = fsolve(eqs, [330.0, 250.0], xtol=1e-12)
    mdl = Model(name, cs2, cv2, 0.0, pion_fock, gprime)
    j0 = esym(mdl, N0)
    nb = N0 * HBARC**3
    cr2 = 8 * M**2 * (JSYM - j0) / nb
    return Model(name, cs2, cv2, cr2, pion_fock, gprime)


def saturation_properties(model):
    h = 0.002
    e = [energy_per_nucleon(model, N0 + d) for d in (-h, 0.0, h)]
    K = 9 * N0**2 * (e[0] - 2 * e[1] + e[2]) / h**2
    L = 3 * N0 * (esym(model, N0 + h) - esym(model, N0 - h)) / (2 * h)
    s = nucleon_state(model, N0 / 2, N0 / 2)
    mL = landau_masses(model, s)[0]
    return dict(n0=N0, E0=e[1], K=K, J=esym(model, N0), L=L, mD=s.md / M, mL=mL / M)


# ----------------------------------------------------------------------------
# Quasiparticle spectra and beta equilibrium
# ----------------------------------------------------------------------------
def spectrum(model, s, species, k):
    """eps_q(k) up to its constant vector shift (which cancels in G_A, G_B)."""
    k = np.asarray(k, float)
    e = np.sqrt(k * k + s.md**2)
    if model.pion_fock:
        same, other = (s.kfn, s.kfp) if species == "n" else (s.kfp, s.kfn)
        e = e + sigma_pi(k, same, other, model.gprime)
    return e


def landau_masses(model, s):
    out = []
    for k, same, other in ((s.kfn, s.kfn, s.kfp), (s.kfp, s.kfp, s.kfn)):
        v = k / math.hypot(k, s.md)
        if model.pion_fock:
            v += float(dsigma_pi_dk(k, same, other, model.gprime))
        out.append(k / v)
    return tuple(out)


def beta_equilibrium(model, nb):
    """npe matter, massless electrons: mu_n = mu_p + mu_e, n_p = n_e."""
    def f(yp):
        s = nucleon_state(model, (1 - yp) * nb, yp * nb)
        return s.mun - s.mup - s.kfp
    yp = brentq(f, 1e-5, 0.5, xtol=1e-12)
    s = nucleon_state(model, (1 - yp) * nb, yp * nb)
    mln, mlp = landau_masses(model, s)
    return dict(nb=nb, yp=yp, state=s, kfn=s.kfn, kfp=s.kfp, kfe=s.kfp, mue=s.kfp,
                md=s.md, mln=mln, mlp=mlp, dp=s.kfn - 2 * s.kfp,
                vdiff=s.vn - s.vp)


def du_threshold(model):
    return brentq(lambda nb: beta_equilibrium(model, nb)["dp"], 0.08, 1.2, xtol=1e-6)


def q_du(st, t9=1.0):
    """Open direct-Urca emissivity (decay + capture), erg cm^-3 s^-1."""
    T = t9 * T9_MEV
    q = 457 * math.pi / 10080 * G_WEAK**2 * (1 + 3 * G_A**2) * st["mln"] * st["mlp"] * st["mue"] * T**6
    return q * Q_UNIT


def q_fm_one(st, t9=1.0):
    """Reference: one direct OPE term, static denominators, k^2 >> m_pi^2.

    Q_1 = (11513/30240) G^2 g_A^2/(2 pi) (f/m_pi)^4 m_Ln^3 m_Lp k_Fp T^8, i.e. the
    Yakovlev et al. (2001) form of FM79 with alpha_n beta_n = 1.
    """
    T = t9 * T9_MEV
    q = 11513 / 30240 * G_WEAK**2 * G_A**2 / (2 * math.pi) * C_PI**2 * st["mln"] ** 3 * st["mlp"] * st["kfp"] * T**8
    return q * Q_UNIT


def q_yakovlev(st, t9=1.0):
    """Yakovlev et al. (2001) Eq. (140)-type formula with this model's masses."""
    nn = st["state"].nn
    alpha = 1.76 - 0.63 * (N0 / nn) ** (2 / 3)
    return 8.1e21 * (st["mln"] / M) ** 3 * (st["mlp"] / M) * (st["yp"] * st["nb"] / N0) ** (1 / 3) * alpha * 0.68 * t9**8


# ----------------------------------------------------------------------------
# Modified Urca: spin operators, kernel, amplitude, angular integral
# ----------------------------------------------------------------------------
_SX = np.array([[0, 1], [1, 0]], complex)
_SY = np.array([[0, -1j], [1j, 0]], complex)
_SZ = np.array([[1, 0], [0, -1]], complex)
_I2 = np.eye(2, dtype=complex)
I4 = np.eye(4, dtype=complex)
SIG_A = np.array([np.kron(s, _I2) for s in (_SX, _SY, _SZ)])      # sigma on slot a
SIG_B = np.array([np.kron(_I2, s) for s in (_SX, _SY, _SZ)])      # sigma on slot b
S_AB = np.einsum("iab,jbc->ijac", SIG_A, SIG_B)                     # sigma_a^i sigma_b^j
SDOTS = np.einsum("iiac->ac", S_AB)                                 # sigma_a . sigma_b
P_SIGMA = 0.5 * (I4 + SDOTS)


@dataclass(frozen=True)
class Kernel:
    """Static one-boson-exchange kernel between quasiparticles, Eq. (obe).

    V(k) = V0(k) + Vtau(k) tau_a.tau_b with
      V0   = -g_s^2/(k^2+m_s^2) + g_w^2/(k^2+m_w^2)                (if isoscalar)
      Vtau = C_pi [g' s_a.s_b - (s_a.k)(s_b.k)/(k^2+m_pi^2)] + (g_r^2/4)/(k^2+m_r^2)
    """
    c_pi: float = C_PI
    m_pi: float = M_PI
    gprime: float = 0.0
    g_sigma2: float = 0.0
    g_omega2: float = 0.0
    g_rho2: float = 0.0
    fprime: float = 0.0      # constant tau.tau term (audit only)
    g_spin: float = 0.0      # constant s.s term (audit only)
    f_const: float = 0.0     # constant isoscalar term (audit only)

    def v0(self, k):
        k2 = np.sum(k * k, axis=-1)
        v = -self.g_sigma2 / (k2 + M_SIGMA**2) + self.g_omega2 / (k2 + M_OMEGA**2) + self.f_const
        return v[:, None, None] * I4 + self.g_spin * SDOTS

    def vtau(self, k):
        k2 = np.sum(k * k, axis=-1)
        tens = np.einsum("ni,nj,ijac->nac", k, k, S_AB)
        out = -self.c_pi * tens / (k2 + self.m_pi**2)[:, None, None]
        out = out + self.c_pi * self.gprime * SDOTS
        out = out + ((self.g_rho2 / 4) / (k2 + M_RHO**2) + self.fprime)[:, None, None] * I4
        return out


def gammas(slot):
    """Weak vertex Gamma^mu on one slot: (1, -g_A sigma)."""
    sig = SIG_A if slot == "a" else SIG_B
    return [I4] + [-G_A * sig[i] for i in range(3)]


GAM_A, GAM_B = gammas("a"), gammas("b")


def geometry(kfn, kfp, kfe, P, S, phi12, phi4e):
    """Fermi-surface momenta for P=|p1+p2|, S=|p4+pe| and two azimuths.

    P along z; S in the x-z plane at the angle fixed by |P - S| = k_Fn.
    """
    n = P.size
    cS = np.clip((P**2 + S**2 - kfn**2) / (2 * P * S), -1, 1)
    sS = np.sqrt(1 - cS**2)
    Pv = np.zeros((n, 3)); Pv[:, 2] = P
    Sv = np.stack([S * sS, np.zeros(n), S * cS], axis=1)
    p3 = Pv - Sv
    r = np.sqrt(np.maximum(kfn**2 - P**2 / 4, 0))
    p1 = 0.5 * Pv + np.stack([r * np.cos(phi12), r * np.sin(phi12), np.zeros(n)], axis=1)
    p2 = Pv - p1
    a = (S**2 + kfp**2 - kfe**2) / (2 * S)
    b = np.sqrt(np.maximum(kfp**2 - a**2, 0))
    e1 = np.stack([cS, np.zeros(n), -sS], axis=1)
    e2 = np.stack([np.zeros(n), np.ones(n), np.zeros(n)], axis=1)
    shat = Sv / S[:, None]
    p4 = a[:, None] * shat + b[:, None] * (np.cos(phi4e)[:, None] * e1 + np.sin(phi4e)[:, None] * e2)
    pe = Sv - p4
    return p1, p2, p3, p4, pe


def amplitude(p1, p2, p3, pe, kernel, dB, dA, drop_q=False):
    """Nucleon operators M^mu (mu=0..3), shape (4, n, 4, 4), Eq. (mu-amplitude).

    dB(|p4+pe|) and dA(|p_i-pe|) are the virtual-nucleon energy denominators.
    drop_q: neglect the lepton momentum in the strong momentum transfers.
    """
    S = np.linalg.norm(p1 + p2 - p3, axis=1)   # = |p4 + pe|

    def t_ops(pa, pb):
        k1 = pa - p3
        kA = k1 if drop_q else pa - pe - p3
        v0, vt = kernel.v0(k1), kernel.vtau(k1)
        vnn, vd = v0 + vt, v0 - vt
        vce = 2 * kernel.vtau(kA)
        iB = (1 / dB(S))[:, None, None]
        iA1 = (1 / dA(np.linalg.norm(pa - pe, axis=1)))[:, None, None]
        iA2 = (1 / dA(np.linalg.norm(pb - pe, axis=1)))[:, None, None]
        out = []
        for mu in range(4):
            out.append(GAM_B[mu] @ vnn * iB + vce @ GAM_A[mu] * iA1 + vd @ GAM_B[mu] * iA2)
        return np.array(out)

    return t_ops(p1, p2) - t_ops(p2, p1) @ P_SIGMA


def spin_sum(Mmu, ehat):
    """sum_spins |M|^2 / G^2 for ultrarelativistic lepton, nu direction averaged."""
    tr = np.einsum("mnab,mnab->mn", Mmu, Mmu.conj()).real          # Tr[M^mu M^mu+]
    cross = np.einsum("nab,inab->in", Mmu[0], Mmu[1:].conj()).real  # Re Tr[M^0 M^i+]
    return tr[0] + tr[1:].sum(0) - 2 * np.sum(ehat.T * cross, axis=0)


@dataclass(frozen=True)
class Grid:
    nS: int = 40
    nx: int = 24
    nphi: int = 20


def mu_integral(kfn, kfp, kfe, kernel, dB, dA, grid=Grid(), drop_q=False):
    """I = int dP dS <sum|M|^2/G^2>_{phi12,phi4e}, Eq. (angular-reduction).

    Returns (I, I_vector), where I_vector is the Fermi (time-component) part.
    """
    xs, ws = leggauss(grid.nS)
    xx, wx = leggauss(grid.nx)
    smin, smax = abs(kfp - kfe), kfp + kfe
    S1 = smin + 0.5 * (smax - smin) * (xs + 1)
    wS = 0.5 * (smax - smin) * ws
    phis = 2 * math.pi * (np.arange(grid.nphi) + 0.5) / grid.nphi
    total = vector = 0.0
    for Si, wSi in zip(S1, wS):
        P1 = kfn + Si * xx
        PP, F12, F4 = np.meshgrid(P1, phis, phis, indexing="ij")
        WW = np.broadcast_to((wx * Si)[:, None, None], PP.shape)
        P, f12, f4, W = PP.ravel(), F12.ravel(), F4.ravel(), WW.ravel()
        SS = np.full_like(P, Si)
        p1, p2, p3, p4, pe = geometry(kfn, kfp, kfe, P, SS, f12, f4)
        Mmu = amplitude(p1, p2, p3, pe, kernel, dB, dA, drop_q)
        ehat = pe / np.linalg.norm(pe, axis=1)[:, None]
        total += wSi * np.sum(W * spin_sum(Mmu, ehat)) / grid.nphi**2
        vector += wSi * np.sum(W * np.einsum("nab,nab->n", Mmu[0], Mmu[0].conj()).real) / grid.nphi**2
    return total, vector


KERNELS = {
    "pi": (),
    "pi+rho": ("rho",),
    "pi+sigma+omega": ("sigma", "omega"),
    "obe": ("sigma", "omega", "rho"),
}


def make_kernel(model, kind):
    kern = Kernel(gprime=model.gprime)
    extra = KERNELS[kind]
    return replace(kern,
                   g_sigma2=model.g_sigma2 if "sigma" in extra else 0.0,
                   g_omega2=model.g_omega2 if "omega" in extra else 0.0,
                   g_rho2=model.g_rho2 if "rho" in extra else 0.0)


def q_mu(st, model, kernel_kind="pi", denominators="medium", t9=1.0, grid=Grid(),
         orderings="AB", vector_fraction=False):
    """Modified-Urca emissivity (neutron branch, electrons; decay + capture).

    Q = T^8 J5 (2 pi)^-14 m_Ln^3 m_Lp mu_e (4 pi)^2 (2 pi)^3 G^2 I   [MeV^5]
    orderings: "AB" (full), "A" or "B" (one time ordering only).
    """
    s = st["state"]
    kern = make_kernel(model, kernel_kind)
    if denominators == "static":
        mue = st["mue"]
        dB = lambda x: np.full_like(x, mue)
        dA = lambda x: np.full_like(x, -mue)
    else:
        en_F = float(spectrum(model, s, "n", s.kfn))
        ep_F = float(spectrum(model, s, "p", s.kfp))
        dB = lambda x: en_F - spectrum(model, s, "n", x)
        dA = lambda x: ep_F - spectrum(model, s, "p", x)
    if orderings == "A":
        dB = (lambda f: (lambda x: np.full_like(x, np.inf)))(dB)
    elif orderings == "B":
        dA = (lambda f: (lambda x: np.full_like(x, np.inf)))(dA)
    I, Iv = mu_integral(st["kfn"], st["kfp"], st["kfe"], kern, dB, dA, grid)
    T = t9 * T9_MEV
    q = T**8 * J5 * (2 * math.pi) ** -14 * st["mln"] ** 3 * st["mlp"] * st["mue"] * (4 * math.pi) ** 2 * (2 * math.pi) ** 3 * G_WEAK**2 * I
    return (q * Q_UNIT, Iv / I) if vector_fraction else q * Q_UNIT


# ----------------------------------------------------------------------------
# Checks
# ----------------------------------------------------------------------------
def run_checks():
    ok = True

    def report(label, value, target, tol):
        nonlocal ok
        good = abs(value - target) <= tol
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] {label}: {value:.6g} (target {target:.6g})")

    print("1. Walecka sigma-omega model with C_s^2=357.4, C_v^2=273.8 (Serot-Walecka; lecture notes)")
    w = Model("walecka", 357.4, 273.8, 0.0, pion_fock=False)
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(lambda n: energy_per_nucleon(w, n), bounds=(0.1, 0.2), method="bounded",
                        options=dict(xatol=1e-7))
    n_sat = r.x
    report("k_F at saturation (fm^-1)", kf(n_sat / 2) / HBARC, 1.30, 0.005)
    report("E/A - M (MeV)", r.fun, -15.8, 0.1)
    s = nucleon_state(w, n_sat / 2, n_sat / 2)
    report("m_D/M", s.md / M, 0.54, 0.005)
    h = 0.002
    e = [energy_per_nucleon(w, n_sat + d) for d in (-h, 0, h)]
    report("K (MeV)", 9 * n_sat**2 * (e[0] - 2 * e[1] + e[2]) / h**2, 546.0, 3.0)

    print("2. One-pion Fock term")
    a = kf(0.08)
    snm = eps_pi(a, a, 0.0) / (0.16 * HBARC**3)
    report("E/A Fock, SNM n=0.16, bare OPE (MeV)", snm, 18.0, 0.1)
    report("contact part alone, SNM (MeV)", 3 / 8 * C_PI * 0.16 * HBARC**3, 24.3, 0.1)
    report("E/A Fock, SNM, g'=1/3 equals Yukawa part (MeV)", eps_pi(a, a, 1 / 3) / (0.16 * HBARC**3), -6.3, 0.1)
    pnm = eps_pi(kf(0.16), 0.0, 0.0) / (0.16 * HBARC**3)
    report("E/A Fock, PNM n=0.16, bare OPE (MeV)", pnm, 13.1, 0.1)

    print("3. Hugenholtz-van Hove: mu_q = d eps/d n_q (finite differences)")
    m = fit_model("check", True, 0.0)
    nn, np_ = 0.15, 0.03
    d = 1e-5
    s0 = nucleon_state(m, nn, np_)
    dn = (nucleon_state(m, nn + d, np_).eps - nucleon_state(m, nn - d, np_).eps) / (2 * d * HBARC**3)
    dp = (nucleon_state(m, nn, np_ + d).eps - nucleon_state(m, nn, np_ - d).eps) / (2 * d * HBARC**3)
    report("mu_n (MeV)", dn, s0.mun, 1e-3)
    report("mu_p (MeV)", dp, s0.mup, 1e-3)

    print("4. Spin-isospin audit (static D=+-1, q dropped, axial only, g_A=1): Sum|M^i|^2/16")
    global G_A, GAM_A, GAM_B
    saved = G_A
    G_A = 1.0
    GAM_A, GAM_B = gammas("a"), gammas("b")
    try:
        p1 = np.array([[1.0, 0.3, -0.2]]); p2 = np.array([[-0.4, 0.9, 0.5]])
        p3 = np.array([[0.2, -0.7, 0.8]]); pe = np.zeros((1, 3))
        one = lambda x: np.ones_like(x)
        mone = lambda x: -np.ones_like(x)

        def axial(kern):
            Mmu = amplitude(p1, p2, p3, pe, kern, one, mone, drop_q=True)
            return np.einsum("mnab,mnab->", Mmu[1:], Mmu[1:].conj()).real / 16

        def vector(kern):
            Mmu = amplitude(p1, p2, p3, pe, kern, one, mone, drop_q=True)
            return np.einsum("nab,nab->", Mmu[0], Mmu[0].conj()).real / 16

        zero = Kernel(c_pi=0.0)
        report("f' tau.tau", axial(replace(zero, fprime=1.0)), 12.0, 1e-10)
        report("g s.s", axial(replace(zero, g_spin=1.0)), 12.0, 1e-10)
        report("g' (s.s)(tau.tau)", axial(replace(zero, c_pi=1.0, gprime=1.0, m_pi=1e30)), 0.0, 1e-10)
        report("f (isoscalar constant)", axial(replace(zero, f_const=1.0)), 0.0, 1e-10)
        report("vector current, f' + g + OPE", vector(replace(Kernel(c_pi=1.0), fprime=0.7, g_spin=0.4)), 0.0, 1e-10)
        # triangular geometry: p3 = p1 + p2, |p1|=|p2|=|p3|, cos(k,k')=-1/2; m_pi -> 0
        c, s_ = math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)
        q1 = np.array([[1.0, 0, 0]]); q2 = np.array([[c, s_, 0]])
        q3 = q1 + q2
        tens = Kernel(c_pi=1.0, m_pi=1e-9)
        Mmu = amplitude(q1, q2, q3, pe, tens, one, mone, drop_q=True)
        coh = np.einsum("mnab,mnab->", Mmu[1:], Mmu[1:].conj()).real / 16
        report("triangular OPE tensor, coherent (21/4)", coh, 21 / 4, 1e-9)
    finally:
        G_A = saved
        GAM_A, GAM_B = gammas("a"), gammas("b")

    print("5. Analytic single direct term: Sum|M|^2 = 64 G^2 g_A^2 C_pi^2 k^4/((k^2+m^2)^2 mu_e^2)")
    k = np.array([[0.0, 0.0, 330.0]])
    pA = np.array([[150.0, 80.0, 400.0]]); pB = np.array([[-90.0, 30.0, -120.0]])
    p3x = pA - k
    mue = 120.0
    kern = Kernel()

    def direct_only(pa, pb):
        k1 = pa - p3x
        vt = kern.vtau(k1)
        out = []
        for mu in range(4):
            out.append(GAM_B[mu] @ vt / mue + vt @ GAM_B[mu] / mue - 2 * vt @ GAM_A[mu] / mue)
        return np.array(out)

    Mmu = direct_only(pA, pB)
    val = spin_sum(Mmu, np.array([[0.0, 0.0, 1.0]]))[0]
    k2 = 330.0**2
    report("ratio to analytic", val / (64 * G_A**2 * C_PI**2 * k2**2 / ((k2 + M_PI**2) ** 2 * mue**2)), 1.0, 1e-10)

    print("6. Angular measure: constant |M|^2 gives 128 pi^4 k_Fp k_Fe/ (k_Fn^3 ...): area 4 k_Fp k_Fe")
    kfn_, kfp_, kfe_ = 340.0, 90.0, 90.0
    xs, ws = leggauss(40); xx, wx = leggauss(24)
    S1 = 0.5 * 2 * kfp_ * (xs + 1); wS = 0.5 * 2 * kfp_ * ws
    area = sum(wSi * np.sum(wx * Si) for Si, wSi in zip(S1, wS))
    report("area / (4 k_Fp k_Fe)", area / (4 * kfp_ * kfe_), 1.0, 1e-10)

    print("7. Triangular limit of the full integral: coherent/one-direct -> 21/16 (m_pi->0, k_Fp<<k_Fn)")
    kern0 = Kernel(m_pi=1e-6)
    kfn_, kfp_ = 400.0, 0.5
    dB = lambda x: np.full_like(x, 100.0)
    dA = lambda x: np.full_like(x, -100.0)
    I = mu_integral(kfn_, kfp_, kfp_, kern0, dB, dA, Grid(12, 12, 12), drop_q=True)[0]
    one_dir = 64 * G_A**2 * C_PI**2 / 100.0**2 * 4 * kfp_ * kfp_
    report("I / (single direct x area)", I / one_dir, 21 / 16, 5e-3)

    print("8. Pauli identity: on antisymmetrized pairs a contact g' C_pi (s.s)(tau.tau) acts as the")
    print("   constant contact -3 g' C_pi, also with momentum-dependent (non-static) denominators")
    dB = lambda x: 60.0 + 1e-3 * x**2
    dA = lambda x: -(80.0 + 5e-4 * x**2)
    g8 = Grid(10, 8, 8)

    def full_I(kern):
        return mu_integral(330.0, 120.0, 120.0, kern, dB, dA, g8)[0]

    report("pi with g'=1/3 / (pi + constant -C_pi)",
           full_I(Kernel(gprime=1 / 3)) / full_I(Kernel(f_const=-C_PI)), 1.0, 1e-10)
    report("g'=1 contact alone / constant -3 C_pi alone",
           full_I(Kernel(gprime=1.0, m_pi=1e30)) / full_I(Kernel(c_pi=0.0, f_const=-3 * C_PI)), 1.0, 1e-10)

    print("9. Nonrelativistic limit of one-meson exchange (appendix): with Dirac spinors,")
    print("   -M/sqrt(16 E1 E2 E3 E4) -> V(k) for slow nucleons; axial contact -> -(2m)^2 s1.s2")
    pauli = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
             np.array([[1, 0], [0, -1]], complex)]
    i2, z2 = np.eye(2), np.zeros((2, 2))
    gam = [np.block([[i2, z2], [z2, -i2]]).astype(complex)] + [np.block([[z2, sk], [-sk, z2]]) for sk in pauli]
    g5 = np.block([[z2, i2], [i2, z2]]).astype(complex)
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    mN, gs9, gw9, f9, ms9, mw9, mp9 = 939.0, 10.0, 12.0, 1.0, 550.0, 783.0, 139.57
    en = lambda p: math.sqrt(p @ p + mN**2)
    sdot = lambda v: sum(vi * sk for vi, sk in zip(v, pauli))
    spinor = lambda p, c: math.sqrt(en(p) + mN) * np.concatenate([c, sdot(p) @ c / (en(p) + mN)])
    bar = lambda v: v.conj() @ gam[0]
    rng9 = np.random.default_rng(9)
    p1, p2, k9 = (rng9.normal(size=3) * 3.0 for _ in range(3))
    p3, p4 = p1 - k9, p2 + k9
    chis = []
    for _ in range(4):
        c = rng9.normal(size=2) + 1j * rng9.normal(size=2)
        chis.append(c / np.linalg.norm(c))
    c1, c2, c3, c4 = chis
    u1, u2, u3, u4 = spinor(p1, c1), spinor(p2, c2), spinor(p3, c3), spinor(p4, c4)
    q4 = np.array([en(p1) - en(p3), *k9])
    q2 = q4 @ eta @ q4
    qs = sum(eta[m_, m_] * q4[m_] * gam[m_] for m_ in range(4))
    norm = math.sqrt(16 * en(p1) * en(p2) * en(p3) * en(p4))
    kk, o13, o24 = k9 @ k9, c3.conj() @ c1, c4.conj() @ c2
    M_s = -gs9**2 * (bar(u3) @ u1) * (bar(u4) @ u2) / (q2 - ms9**2)
    J1 = np.array([bar(u3) @ g @ u1 for g in gam])
    J2 = np.array([bar(u4) @ g @ u2 for g in gam])
    M_w = gw9**2 * (J1 @ eta @ J2) / (q2 - mw9**2)
    M_p = -(f9 / mp9)**2 * (bar(u3) @ qs @ g5 @ u1) * (bar(u4) @ qs @ g5 @ u2) / (q2 - mp9**2)
    V_s = -gs9**2 / (kk + ms9**2) * o13 * o24
    V_w = gw9**2 / (kk + mw9**2) * o13 * o24
    V_p = -(f9 / mp9)**2 * (c3.conj() @ sdot(k9) @ c1) * (c4.conj() @ sdot(k9) @ c2) / (kk + mp9**2)
    report("sigma: -M/norm / V_sigma", (-M_s / norm / V_s).real, 1.0, 1e-3)
    report("omega: -M/norm / V_omega", (-M_w / norm / V_w).real, 1.0, 1e-3)
    report("pion:  -M/norm / V_pi", (-M_p / norm / V_p).real, 1.0, 1e-3)
    A1 = np.array([bar(u3) @ g @ g5 @ u1 for g in gam])
    A2 = np.array([bar(u4) @ g @ g5 @ u2 for g in gam])
    ss = sum((c3.conj() @ sk @ c1) * (c4.conj() @ sk @ c2) for sk in pauli)
    report("contact: A1.A2 / (-(2m)^2 s1.s2)", (A1 @ eta @ A2 / (-(2 * mN)**2 * ss)).real, 1.0, 1e-3)

    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return ok


# ----------------------------------------------------------------------------
# Production run: tables, CSV, figures
# ----------------------------------------------------------------------------
def fmt(x, nd=3):
    return f"{x:.{nd}f}"


def sci(x):
    m, e = f"{x:.2e}".split("e")
    return f"${m}\\times10^{{{int(e)}}}$"


def delta_u(st):
    """Potential part of mu_e: mu_e - [E*(k_Fn) - E*(k_Fp)] = U_n(k_Fn) - U_p(k_Fp)."""
    s = st["state"]
    return st["mue"] - (math.hypot(s.kfn, s.md) - math.hypot(s.kfp, s.md))


def main():
    models = {
        "H": fit_model("H", pion_fock=False),
        "HF": fit_model("HF", pion_fock=True, gprime=0.0),
        "HF13": fit_model("HF13", pion_fock=True, gprime=1 / 3),
    }
    labels = {"H": r"H", "HF": r"HF$_\pi$, $g'=0$", "HF13": r"HF$_\pi$, $g'=1/3$"}
    sat = {k: saturation_properties(m) for k, m in models.items()}
    ndu = {k: du_threshold(m) for k, m in models.items()}
    for k, m in models.items():
        print(k, m, sat[k], "n_DU =", ndu[k])
    main_m = models["HF"]

    out = ["% Generated by toy_model.py; do not edit."]

    def macro(name, value):
        out.append(r"\newcommand{\%s}{%s}" % (name, value))

    # Table: parameters and saturation properties
    t = [r"\begin{tabular}{@{}lrrrrrrrr@{}}\toprule",
         r"model & $C_s^2$ & $C_v^2$ & $C_\rho^2$ & $K$ (MeV) & $L$ (MeV) & $m_D/m$ & $m_L/m$ & $n_{\rm DU}$ (fm$^{-3}$)\\ \midrule"]
    for k, m in models.items():
        q = sat[k]
        t.append(f"{labels[k]} & {m.cs2:.1f} & {m.cv2:.1f} & {m.cr2:.1f} & {q['K']:.0f} & {q['L']:.0f} & "
                 f"{q['mD']:.3f} & {q['mL']:.3f} & {ndu[k]:.3f}\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toyparamtable", "%\n" + "\n".join(t))

    # Density scan of the main model
    scan = [round(0.08 + 0.02 * i, 2) for i in range(11)]
    scan = [n for n in scan if n < 0.97 * ndu["HF"]]
    rows = []
    for nb in scan:
        st = beta_equilibrium(main_m, nb)
        ref = q_fm_one(st)
        row = dict(nb=nb, yp=st["yp"], kfn=st["kfn"], kfp=st["kfp"], mue=st["mue"], dp=st["dp"],
                   dU=delta_u(st), md=st["md"] / M, mln=st["mln"] / M, mlp=st["mlp"] / M,
                   q_ref=ref, q_yak=q_yakovlev(st), q_du=q_du(st))
        for kk in ("pi", "obe"):
            for dd in ("static", "medium"):
                row[f"r_{dd}_{kk}"] = q_mu(st, main_m, kk, dd) / ref
        rows.append(row)
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})

    show = [r for r in rows if abs(r["nb"] * 100 % 4) < 1e-9]
    t = [r"\begin{tabular}{@{}rrrrrrrrr@{}}\toprule",
         r"$n_B$ & $Y_p$ & $k_{Fn}$ & $k_{Fp}=\mu_e$ & $\delta p$ & $\Delta U$ & $m_D/m$ & $m_{L,n}/m$ & $m_{L,p}/m$\\",
         r"(fm$^{-3}$) & & (MeV) & (MeV) & (MeV) & (MeV) & & & \\ \midrule"]
    for r in show:
        t.append(f"{r['nb']:.2f} & {r['yp']:.4f} & {r['kfn']:.1f} & {r['kfp']:.1f} & {r['dp']:.1f} & "
                 f"{r['dU']:.1f} & {r['md']:.3f} & {r['mln']:.3f} & {r['mlp']:.3f}\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toycomptable", "%\n" + "\n".join(t))

    t = [r"\begin{tabular}{@{}rrrrrrr@{}}\toprule",
         r" & \multicolumn{2}{c}{$\pi$ kernel} & \multicolumn{2}{c}{$\sigma\omega\rho\pi$ kernel} & & \\ \cmidrule(lr){2-3}\cmidrule(lr){4-5}",
         r"$n_B$ (fm$^{-3}$) & static & medium & static & medium & $Q_1$ & $Q_{\rm YKGH}$\\ \midrule"]
    for r in show:
        t.append(f"{r['nb']:.2f} & {r['r_static_pi']:.2f} & {r['r_medium_pi']:.2f} & {r['r_static_obe']:.2f} & "
                 f"{r['r_medium_obe']:.2f} & {sci(r['q_ref'])} & {sci(r['q_yak'])}\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toyratetable", "%\n" + "\n".join(t))

    # Decomposition at n_B = 0.16: kernel pieces, time orderings, vector fraction
    st = beta_equilibrium(main_m, 0.16)
    ref = q_fm_one(st)
    names = {"pi": r"$\pi$", "pi+rho": r"$\pi+\rho$", "pi+sigma+omega": r"$\pi+\sigma+\omega$",
             "obe": r"$\sigma\omega\rho\pi$"}
    t = [r"\begin{tabular}{@{}lrrr@{}}\toprule",
         r"kernel & $R$, static & $R$, medium & Fermi share, medium\\ \midrule"]
    for kk in KERNELS:
        rs = q_mu(st, main_m, kk, "static") / ref
        qm, fv = q_mu(st, main_m, kk, "medium", vector_fraction=True)
        t.append(f"{names[kk]} & {rs:.2f} & {qm / ref:.2f} & {100 * fv:.0f}\\%\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toydecomptable", "%\n" + "\n".join(t))

    t = [r"\begin{tabular}{@{}lrrrr@{}}\toprule",
         r"denominators & $|A|^2$ & $|B|^2$ & $2\,\mathrm{Re}\,A^*B$ & total\\ \midrule"]
    for dd in ("static", "medium"):
        full = q_mu(st, main_m, "pi", dd) / ref
        qa = q_mu(st, main_m, "pi", dd, orderings="A") / ref
        qb = q_mu(st, main_m, "pi", dd, orderings="B") / ref
        t.append(f"{dd} & {qa:.2f} & {qb:.2f} & ${full - qa - qb:.2f}$ & {full:.2f}\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toyorderingtable", "%\n" + "\n".join(t))

    # Sensitivity to the EOS model at n_B = 0.16
    t = [r"\begin{tabular}{@{}lrrrrrrr@{}}\toprule",
         r"model & $Y_p$ & $m_{L,n}/m$ & $m_{L,p}/m$ & $\delta p$ (MeV) & $Q_1$ & $R$, static & $R$, medium\\ \midrule"]
    for k, m in models.items():
        s2 = beta_equilibrium(m, 0.16)
        r1 = q_fm_one(s2)
        t.append(f"{labels[k]} & {s2['yp']:.4f} & {s2['mln'] / M:.3f} & {s2['mlp'] / M:.3f} & {s2['dp']:.1f} & "
                 f"{sci(r1)} & {q_mu(s2, m, 'pi', 'static') / r1:.2f} & {q_mu(s2, m, 'pi', 'medium') / r1:.2f}\\\\")
    t.append(r"\bottomrule\end{tabular}")
    macro("toysenstable", "%\n" + "\n".join(t))

    # Scalars quoted in the text
    a = kf(N0 / 2)
    macro("toyFockSNM", fmt(eps_pi(a, a, 0.0) / (N0 * HBARC**3), 1))
    macro("toyFockPNM", fmt(eps_pi(kf(N0), 0.0, 0.0) / (N0 * HBARC**3), 1))
    macro("toyCpi", fmt(C_PI * HBARC**3, 1))
    pref = q_fm_one(dict(mln=M, mlp=M, kfp=kf(N0)))
    macro("toyQonePref", f"{pref / 1e21:.2f}")
    alt = pref * (1.26 / G_A) ** 2 * (M_PI / 139.57) ** 4
    macro("toyQonePrefYak", f"{alt / 1e21:.2f}")
    for k in models:
        macro("toynDU" + {"H": "H", "HF": "HF", "HF13": "HFthird"}[k], f"{ndu[k]:.3f}")
    (HERE / "toy_tables.tex").write_text("\n".join(out) + "\n")

    with open(HERE / "toy_results.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})

    make_figures(models, ndu, rows)


def make_figures(models, ndu, rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir = HERE / "figures"
    figdir.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "legend.fontsize": 7.5,
                         "pdf.fonttype": 42})
    col = {"H": "#2450A0", "HF": "#085846"}
    lab = {"H": r"H ($\sigma\omega\rho$ Hartree)", "HF": r"HF$_\pi$ (+ one-pion Fock)"}

    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.9))
    n = np.linspace(0.02, 0.40, 100)
    for k in ("H", "HF"):
        m = models[k]
        ax[0].plot(n, [energy_per_nucleon(m, x) for x in n], color=col[k], label=lab[k])
        ax[0].plot(n, [energy_per_nucleon(m, x, 1e-7) for x in n], color=col[k], ls="--")
    ax[0].axhline(0, color="0.6", lw=0.5)
    ax[0].plot([N0], [E0], "k+", ms=7)
    ax[0].set_xlabel(r"$n_B$ (fm$^{-3}$)"); ax[0].set_ylabel(r"$E/A-M$ (MeV)")
    ax[0].set_ylim(-20, 70)
    ax[0].legend(frameon=False, loc="upper left")
    ax[0].set_title("solid: symmetric matter; dashed: neutron matter", fontsize=8)
    nb = np.linspace(0.06, 0.34, 57)
    for k in ("H", "HF"):
        ax[1].plot(nb, [beta_equilibrium(models[k], x)["yp"] for x in nb], color=col[k], label=lab[k])
        ax[1].axvline(ndu[k], color=col[k], ls=":", lw=0.8)
    ax[1].axhline(1 / 9, color="0.5", lw=0.6, ls="--")
    ax[1].text(0.065, 1 / 9 + 0.003, r"direct-Urca threshold $Y_p=1/9$", fontsize=7, color="0.35")
    ax[1].set_xlabel(r"$n_B$ (fm$^{-3}$)"); ax[1].set_ylabel(r"$Y_p$ ($npe$, $\beta$ equilibrium)")
    fig.tight_layout()
    fig.savefig(figdir / "eos.pdf")
    plt.close(fig)

    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.9))
    m = models["HF"]
    s = beta_equilibrium(m, 0.16)["state"]
    k = np.linspace(1.0, 450.0, 200)
    for sp, c, kfq in (("n", "#085846", s.kfn), ("p", "#883B76", s.kfp)):
        e0 = float(spectrum(m, s, sp, kfq))
        ax[0].plot(k, spectrum(m, s, sp, k) - e0, color=c, label=f"${sp}$: Dirac + pion Fock")
        ax[0].plot(k, np.sqrt(k**2 + s.md**2) - math.hypot(kfq, s.md), color=c, ls="--", lw=0.8,
                   label=f"${sp}$: Dirac part only")
        ax[0].axvline(kfq, color=c, ls=":", lw=0.7)
    ax[0].set_xlabel(r"$k$ (MeV)"); ax[0].set_ylabel(r"$\varepsilon_q(k)-\varepsilon_q(k_{Fq})$ (MeV)")
    ax[0].set_ylim(-110, 270)
    ax[0].legend(frameon=False, loc="upper left", fontsize=6.5)
    ax[0].set_title(r"HF$_\pi$, $n_B=0.16$ fm$^{-3}$, $\beta$ equilibrium", fontsize=8)
    nbs = [r["nb"] for r in rows]
    ax[1].semilogy(nbs, [r["r_static_pi"] * r["q_ref"] for r in rows], "o-", color="#2450A0", ms=3,
                   label=r"$\pi$, static $\mp1/\mu_e$")
    ax[1].semilogy(nbs, [r["r_medium_pi"] * r["q_ref"] for r in rows], "s-", color="#085846", ms=3,
                   label=r"$\pi$, medium $G_A,G_B$")
    ax[1].semilogy(nbs, [r["r_medium_obe"] * r["q_ref"] for r in rows], "^-", color="#A9570C", ms=3,
                   label=r"$\sigma\omega\rho\pi$, medium")
    ax[1].semilogy(nbs, [r["q_yak"] for r in rows], "k--", lw=0.8, label="YKGH formula, same masses")
    ax[1].axvline(ndu["HF"], color="0.5", ls=":", lw=0.8)
    ax[1].set_xlabel(r"$n_B$ (fm$^{-3}$)"); ax[1].set_ylabel(r"$Q_{\rm MU}$ at $T_9=1$ (erg cm$^{-3}$ s$^{-1}$)")
    ax[1].set_ylim(1e19, 1e24)
    ax[1].legend(frameon=False, loc="upper left", fontsize=6.5)
    fig.tight_layout()
    fig.savefig(figdir / "spectrum-rates.pdf")
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="run the analytic checks only")
    args = ap.parse_args()
    if args.check:
        raise SystemExit(0 if run_checks() else 1)
    main()
