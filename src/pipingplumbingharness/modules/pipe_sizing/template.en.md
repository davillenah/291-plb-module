# Introduction

This document presents the hydraulic sizing of @@LINES@@ pipe lines: the smallest size of catalogue @@CATALOGUE@@ that keeps the velocity and the friction loss within the declared limits, with its pressure drop.

# Design data

The fluid is @@FLUID@@, with a density of @@DENSITY@@ kg/m³ and a dynamic viscosity of @@VISCOSITY@@ Pa·s (@@FLUID_SOURCE@@). A velocity of at most @@V_MAX@@ m/s is allowed @@GRADIENT_LIMIT@@ (@@LIMITS_SOURCE@@). The sizes, their inner diameters and their roughness are those of catalogue @@CATALOGUE@@.

# General calculation methodology

For each line and each catalogue size, from the smallest, the velocity, the Reynolds number and the friction loss by Darcy-Weisbach are calculated:

$$v = \frac{4\,Q}{\pi\,D^2} \qquad Re = \frac{\rho\,v\,D}{\mu} \qquad \frac{\Delta p}{L} = \frac{f}{D}\,\frac{\rho\,v^2}{2}$$

The friction factor is $f = 64/Re$ in laminar flow ($Re < 2300$) and otherwise the root of the Colebrook-White equation:

$$\frac{1}{\sqrt{f}} = -2\,\log_{10}\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{Re\,\sqrt{f}}\right)$$

Where:

- $Q$: flow of the line, in m³/s.
- $D$: inner diameter of the size, in m.
- $\rho$, $\mu$: density and dynamic viscosity of the fluid.
- $\varepsilon$: absolute roughness of the size, in m.
- $L$: design length, the length of the line plus the equivalent length of its fittings, in m.

The smallest size within the limits is adopted. Between $Re = 2300$ and $Re = 4000$ the regime is transitional and is flagged.

# Calculation

@@TABLE@@

# Results

@@TOTAL_OK@@ of @@LINES@@ lines meet the declared limits with a catalogue size.

# Conclusions

@@OPEN_MATTERS@@

# References

- Darcy-Weisbach equation and Colebrook-White equation of the friction factor.
- Fluid properties, limits and catalogue declared by the project, with their source.

# Annexes

## Annex A - Input data

The inputs are the fluid with its properties, the velocity and friction limits, the catalogue of sizes and the lines with their flow, their length and the equivalent length of their fittings.
