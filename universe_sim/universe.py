"""Hidden universe simulator for the paradigm-change project.

Implements the five draft principles in ../world_design.md exactly, as an
event-driven simulation on a closed ring of K cells:

  P1 Granularity   load a_i is a non-negative integer; movers are whole units
  P2 Extent        raw extent f(a) = (1 + kappa*a)**(-gamma)
  P3 Closure       actual extent w_i = W * f(a_i) / sum_j f(a_j)
  P4 Constant pace a mover covers extent at pace c (with small per-cell jitter)
  P5 Carry and drop  a mover leaving cell i that is not already carrying picks
                   up one load unit with probability eta * a_i / (1 + a_i),
                   carries it while it covers a fixed extent D, then sets it
                   down in whatever cell it is in. Carried load is in no cell.

THIS FILE MUST NEVER BE VISIBLE TO SCIENTIST AGENTS.

Usage:
    from universe import Universe
    u = Universe(K=200, load=np.zeros(200, int), seed=1)
    u.add_mover(cell=0, heading=+1)
    rec = u.run(duration=500.0, detectors=[0, 100])
"""
from __future__ import annotations

import numpy as np

# Placeholder constants (see world_design.md). Tuned in validate.py.
DEFAULTS = dict(kappa=0.03, gamma=0.7, pace=1.0, cell_extent=1.0, eta=0.05, jitter=0.002, carry=5.5)


class Universe:
    def __init__(self, K, load, seed=0, **consts):
        p = {**DEFAULTS, **consts}
        self.K = int(K)
        self.kappa, self.gamma = p["kappa"], p["gamma"]
        self.c, self.eta, self.jitter = p["pace"], p["eta"], p["jitter"]
        self.W = self.K * p["cell_extent"]  # total extent, fixed forever (P3)
        self.D = p["carry"] * p["cell_extent"]  # extent a picked-up unit is carried (P5)
        self.a = np.array(load, dtype=np.int64).copy()
        assert self.a.shape == (self.K,) and (self.a >= 0).all()
        self.fa = self._f(self.a)
        self.S = float(self.fa.sum())
        self.rng = np.random.default_rng(seed)
        self.t = 0.0
        self.cells = np.zeros(0, dtype=np.int64)   # cell index of each mover
        self.head = np.zeros(0, dtype=np.int64)    # +1 or -1
        self.rem = np.zeros(0)                     # fraction of current cell still to cover
        self.mpace = np.zeros(0)                   # mover's pace in its current cell
        self.carrying = np.zeros(0, dtype=bool)
        self.carry_left = np.zeros(0)              # extent still to cover before dropping
        self.pick_cell = np.zeros(0, dtype=np.int64)
        self.n_drag = 0
        self.hops = []                             # (pick cell, drop cell), internal only

    def _f(self, a):
        return (1.0 + self.kappa * a) ** (-self.gamma)

    def _draw_pace(self, n=None):
        if self.jitter == 0:
            return self.c if n is None else np.full(n, self.c)
        return self.c * np.exp(self.jitter * self.rng.standard_normal(n))

    def add_mover(self, cell, heading, frac_done=0.0):
        self.cells = np.append(self.cells, int(cell) % self.K)
        self.head = np.append(self.head, 1 if heading > 0 else -1)
        self.rem = np.append(self.rem, 1.0 - frac_done)
        self.mpace = np.append(self.mpace, self._draw_pace())
        self.carrying = np.append(self.carrying, False)
        self.carry_left = np.append(self.carry_left, 0.0)
        self.pick_cell = np.append(self.pick_cell, -1)
        return len(self.cells) - 1

    def _set_load(self, cell, delta):
        self.a[cell] += delta
        new = self._f(self.a[cell])
        self.S += new - self.fa[cell]
        self.fa[cell] = new

    def widths(self):
        return self.W * self.fa / self.S

    def run(self, duration, detectors=(), snapshot_times=(), snapshot_cells=None):
        """Advance by `duration`.

        detectors: boundary indices. Boundary b sits between cell b and cell b+1.
        Returns dict with 'crossings' (list of (time, mover, boundary, heading))
        and 'snapshots' (list of (time, load array)).
        """
        det = set(int(d) % self.K for d in detectors)
        snaps = sorted(snapshot_times)
        si = 0
        crossings, snapshots = [], []
        t_end = self.t + duration
        K, W = self.K, self.W
        if len(self.cells) == 0:
            self.t = t_end
            return dict(crossings=crossings, snapshots=[(s, (self.a.copy() if snapshot_cells is None else self.a[snapshot_cells].copy())) for s in snaps])
        while True:
            rate = self.S * self.mpace / (W * self.fa[self.cells])  # cell-fraction per unit time
            texit = self.rem / rate
            k = int(np.argmin(texit))
            dt = texit[k]
            drop = False
            if self.carrying.any():
                tdrop = np.where(self.carrying, self.carry_left / self.mpace, np.inf)
                kd = int(np.argmin(tdrop))
                if tdrop[kd] < dt:
                    k, dt, drop = kd, tdrop[kd], True
            t_next = self.t + dt
            while si < len(snaps) and snaps[si] <= min(t_next, t_end):
                snapshots.append((snaps[si], (self.a.copy() if snapshot_cells is None else self.a[snapshot_cells].copy())))
                si += 1
            if t_next > t_end:
                self.rem -= (t_end - self.t) * rate
                self.carry_left -= (t_end - self.t) * self.mpace * self.carrying
                self.t = t_end
                break
            self.rem -= dt * rate
            self.carry_left -= dt * self.mpace * self.carrying
            self.t = t_next
            if drop:
                self._set_load(int(self.cells[k]), +1)
                self.carrying[k] = False
                self.hops.append((int(self.pick_cell[k]), int(self.cells[k])))
                continue
            i, h = int(self.cells[k]), int(self.head[k])
            j = (i + h) % K
            b = i if h > 0 else j
            if b in det:
                crossings.append((self.t, k, b, h))
            ai = self.a[i]
            if (self.eta > 0 and ai > 0 and not self.carrying[k]
                    and self.rng.random() < self.eta * ai / (1.0 + ai)):
                self._set_load(i, -1)
                self.carrying[k] = True
                self.carry_left[k] = self.D
                self.pick_cell[k] = i
                self.n_drag += 1
            self.cells[k] = j
            self.rem[k] = 1.0
            self.mpace[k] = self._draw_pace()
        return dict(crossings=crossings, snapshots=snapshots)
