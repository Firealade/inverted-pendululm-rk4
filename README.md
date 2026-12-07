# Inverted Pendulum on a Cart (RK4 Simulation)

Numerical modeling, custom Fourth-Order Runge-Kutta (RK4) integration, and real-time `pygame` simulation of an inverted pendulum on a cart, including manual keyboard control and state-feedback automatic balancing modes.

## Repository Contents
* `inverted_pendulum.py` — Complete Python simulation with a custom RK4 solver (no external ODE libraries).
* `Derivations_and_Proofs.pdf` — Handwritten derivation of the equations of motion, linearization, and pole-placement proofs for the control laws.

## System Parameters & Initial Conditions ($t = 0$)
* Cart mass: $M = 1.0\text{ kg}$
* Pendulum bob mass: $m = 0.2\text{ kg}$
* Massless rod length: $l = 1.5\text{ m}$
* Gravity: $g = 9.81\text{ m/s}^2$
* Initial state: $x(0) = 0\text{ m}$, $\dot{x}(0) = 0\text{ m/s}$, $\theta(0) = 9^\circ$, $\dot{\theta}(0) = 0\text{ rad/s}$

## How to Run
1. Install `pygame` (or `pygame-ce`):
   ```bash
   pip install pygame-ce
