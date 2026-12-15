# Introducción

Este documento presenta el dimensionamiento hidráulico de @@LINES@@ líneas de cañería: la menor medida del catálogo @@CATALOGUE@@ que mantiene la velocidad y la pérdida por fricción dentro de los límites declarados, con su caída de presión.

# Datos de diseño

El fluido es @@FLUID@@, con densidad de @@DENSITY@@ kg/m³ y viscosidad dinámica de @@VISCOSITY@@ Pa·s (@@FLUID_SOURCE@@). Se admite una velocidad de a lo sumo @@V_MAX@@ m/s @@GRADIENT_LIMIT@@ (@@LIMITS_SOURCE@@). Las medidas, sus diámetros interiores y sus rugosidades son las del catálogo @@CATALOGUE@@.

# Metodología general de cálculo

Para cada línea y cada medida del catálogo, de menor a mayor, se calcula la velocidad, el número de Reynolds y la pérdida por fricción según Darcy-Weisbach:

$$v = \frac{4\,Q}{\pi\,D^2} \qquad Re = \frac{\rho\,v\,D}{\mu} \qquad \frac{\Delta p}{L} = \frac{f}{D}\,\frac{\rho\,v^2}{2}$$

El factor de fricción es $f = 64/Re$ en régimen laminar ($Re < 2300$) y, en otro caso, la raíz de la ecuación de Colebrook-White:

$$\frac{1}{\sqrt{f}} = -2\,\log_{10}\left(\frac{\varepsilon/D}{3{,}7} + \frac{2{,}51}{Re\,\sqrt{f}}\right)$$

Donde:

- $Q$: caudal de la línea, en m³/s.
- $D$: diámetro interior de la medida, en m.
- $\rho$, $\mu$: densidad y viscosidad dinámica del fluido.
- $\varepsilon$: rugosidad absoluta de la medida, en m.
- $L$: longitud de cálculo, la de la línea más la longitud equivalente de sus accesorios, en m.

Se adopta la menor medida que cumple los límites. Entre $Re = 2300$ y $Re = 4000$ el régimen es de transición y se señala.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

@@TOTAL_OK@@ de @@LINES@@ líneas cumplen los límites declarados con una medida del catálogo.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Ecuación de Darcy-Weisbach y ecuación de Colebrook-White del factor de fricción.
- Propiedades del fluido, límites y catálogo declarados por el proyecto, con su fuente.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son el fluido con sus propiedades, los límites de velocidad y de pérdida por fricción, el catálogo de medidas y las líneas con su caudal, su longitud y la longitud equivalente de sus accesorios.
