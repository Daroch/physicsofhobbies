---
title: "250 Ω en unos auriculares: por qué tu móvil no los mueve bien"
pubDate: 2026-12-22
description: "Conectas unos auriculares de 250 ohmios al móvil y suenan flojos: la razón es pura ley de Ohm aplicada a un transductor dinámico."
category: "acústica"
image: "/images/blog/2026-12-22-250-en-unos-auriculares-por-que-tu-movil-no-los-mueve-bien.jpg"
tags: ["ciencia", "hobbies", "divulgación"]
amazonUrl: "https://www.amazon.es/dp/B0006NL5SM?tag=physicsofhobbies-21"
productName: "beyerdynamic DT 770 Pro 250 Ohm Auriculares de Estudio"
---

Conectas unos auriculares de estudio al móvil, subes el volumen al máximo y el sonido sigue flojo, sin cuerpo, como si el teléfono se quedara corto de fuelle. No es un fallo del cable ni del archivo de audio: es que el teléfono no está diseñado para mover esa carga. Y la carga, en este caso, se mide en ohmios.

Dentro de cada auricular hay un transductor dinámico: una bobina de hilo muy fino suspendida en el campo de un imán permanente, pegada a un diafragma. Cuando haces pasar corriente por esa bobina, la fuerza de Lorentz la empuja hacia adelante y hacia atrás, y ese movimiento empuja el aire generando la onda sonora. Cuanta más corriente circule, más se mueve el diafragma y más presión sonora produce. La corriente que realmente llega a la bobina depende de la ley de Ohm, $I = V/Z$, donde $Z$ es la impedancia del auricular. Con una impedancia de 250 Ω necesitas bastante más voltaje de salida que con unos de 32 Ω para conseguir la misma corriente, y por tanto el mismo volumen. La salida de un móvil está pensada para mover cargas bajas con poco voltaje; frente a 250 Ω, se queda corta.

La fórmula de la potencia lo deja aún más claro: $P = V^2/Z$. Si duplicas la impedancia y mantienes el mismo voltaje de salida, la potencia que llega al transductor se reduce a la mitad. Por eso la cifra que debes mirar en un amplificador o una interfaz de audio no es solo la potencia en mW, sino el voltaje de salida (RMS) que es capaz de entregar, y comprobar que esa salida está pensada para cargas de alta impedancia. Un error habitual es fijarse solo en la potencia admisible del auricular (en este modelo, 100 mW) pensando que es lo que hace falta para alimentarlo: en realidad esa cifra es un límite máximo de seguridad térmica de la bobina, no la potencia necesaria para sonar bien.

Prueba rápida, si quieres comprobarlo tú mismo: 1) reproduce el mismo tema a mitad de volumen desde el móvil y anota la sensación de nivel. 2) Reproduce el mismo tema desde una interfaz de audio o un amplificador de auriculares dedicado, también a mitad de su recorrido de volumen. 3) Compara: si con la interfaz necesitas mover el potenciómetro mucho menos para llegar al mismo nivel percibido, es la impedancia hablando. 4) Si tienes un multímetro, mide el voltaje AC en la salida de línea de cada equipo con la misma señal de prueba (un tono de 1 kHz) y verás la diferencia numérica directamente.

Los beyerdynamic DT 770 Pro de 250 Ω están pensados precisamente para ese escenario: un estudio con interfaz de audio o amplificador de auriculares, no un móvil. Su ficha declara un nivel de presión sonora nominal de 96 dB (el fabricante no especifica si es por mW o por voltio de entrada, lo cual limita comparar directamente esta cifra con otros modelos) y una potencia admisible de 100 mW, con distorsión armónica por debajo del 0,2 %. El diseño cerrado, junto a un aislamiento declarado de aproximadamente 18 dBA en esta versión de 250 Ω, los hace adecuados para grabar sin fuga de sonido hacia el micrófono, aunque a costa de necesitar una fuente con más voltaje de salida que la de un reproductor portátil.