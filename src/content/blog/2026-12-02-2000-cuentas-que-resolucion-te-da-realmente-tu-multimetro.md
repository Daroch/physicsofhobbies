---
title: "2000 cuentas: qué resolución te da realmente tu multímetro"
pubDate: 2026-12-02
description: "Entiende qué significa «2000 cuentas» en la pantalla de tu multímetro y por qué decide si ves 12,6 V o solo 12 V en la batería del coche."
category: "electrónica"
image: "/images/blog/2026-12-02-2000-cuentas-que-resolucion-te-da-realmente-tu-multimetro.jpg"
tags: ["ciencia", "hobbies", "divulgación"]
amazonUrl: "https://www.amazon.es/dp/B01ISAMUA6?tag=physicsofhobbies-21"
productName: "AstroAI Multímetro Digital 2000 Cuentas para Uso Doméstico y"
---

Conectas el multímetro a la batería del coche para comprobar si está a 12,6 V (carga plena) o ha bajado a 12,2 V (empieza a preocupar), y la pantalla te da un número que parece fijo, sin decimales útiles. No es que el aparato falle: es que su resolución tiene un límite físico, y ese límite viene marcado por una cifra que casi nadie lee en la caja: las «cuentas».

Un multímetro digital no mide voltaje de forma continua, lo cuantifica. Dentro hay un conversor analógico-digital (ADC) que divide el rango de medida en un número finito de escalones, y ese número es precisamente lo que el fabricante anuncia como «cuentas». Con 2000 cuentas, en un rango de 20 V el aparato solo puede distinguir $\Delta V = 20\text{V} / 2000 = 0{,}01\text{V}$, es decir, 10 milivoltios de resolución teórica. Si en cambio seleccionas el rango de 200 V para medir esos mismos 12 V, la resolución cae a 100 mV, y ya no distingues la diferencia entre una batería sana y una que empieza a fallar. La cifra de cuentas no te dice la precisión del instrumento (eso lo marca la tolerancia que declare el fabricante), pero sí el techo de detalle que puedes llegar a ver.

El error más común es dejar el multímetro en modo automático de rango sin comprobar en qué escala real está trabajando, o peor, elegir manualmente un rango demasiado amplio por pereza. Para exprimir las 2000 cuentas, selecciona siempre el rango más pequeño que no sature la lectura: si esperas un valor entre 0 y 15 V, usa el rango de 20 V, no el de 200 V. Así cada cuenta vale menos voltios y tu lectura gana una cifra decimal de información real, no inventada por el display.

**Prueba rápida**
1. Mide una pila de 1,5 V nueva en el rango de 2 V (si tu multímetro lo tiene) y anota el valor con sus decimales.
2. Repite la medida en el rango de 20 V y compara cuántos decimales conserva la pantalla.
3. Calcula la resolución teórica de cada rango dividiendo el fondo de escala entre 2000.
4. Verifica que la diferencia entre ambas lecturas coincide con esa resolución, no con un fallo del aparato.

El AstroAI de 2000 cuentas se sitúa en la gama de entrada para uso doméstico y de automóvil: suficiente resolución para diagnósticos básicos de batería, continuidad o tensión de un enchufe, pero su ficha no detalla si incorpora autorango ni si mide en verdadero valor eficaz (TRMS), dos datos que sí te importan si vas a medir señales no senoidales como las de un variador de velocidad. Para las tareas que describe el nombre del producto —comprobaciones en casa y en el coche— la resolución de 2000 cuentas cubre el margen habitual sin pretender ser una herramienta de laboratorio.

---

**¿Comparando modelos?** En [Mejor multímetro digital: pinza o puntas y si lleva TRMS](/blog/2026-10-31-mejor-multimetro-digital-pinza-o-puntas-y-si-lleva-trms/) analizo varias fichas de este tipo de producto y qué dato de la ficha decide la compra.
