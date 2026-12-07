---
title: "La ley de Faraday detrás de tu pinza amperimétrica"
pubDate: 2026-12-07
description: "Abrir una pinza alrededor de un cable vivo y leer amperios sin cortar nada parece magia, pero es inducción electromagnética pura."
category: "electrónica"
image: "/images/blog/2026-12-07-la-ley-de-faraday-detras-de-tu-pinza-amperimetrica.jpg"
tags: ["ciencia", "hobbies", "divulgación"]
amazonUrl: "https://www.amazon.es/dp/B07PLYY8RJ?tag=physicsofhobbies-21"
productName: "Proster Pinza Amperimétrica 2000 Cuentas 600A TRMS NCV"
---

Tienes un cable en el cuadro eléctrico con corriente circulando y necesitas saber cuántos amperios pasan por él. Cortar el conductor para intercalar un multímetro en serie significa apagar el circuito, pelar cable y asumir un riesgo que no te apetece si la instalación sigue viva. Una pinza amperimétrica te deja rodear el cable sin tocar el cobre y obtener la lectura igual.

El truco no tiene nada de misterioso: es la ley de inducción de Faraday. Cuando abres la mordaza de la pinza, estás colocando un núcleo de ferrita en forma de anillo alrededor del conductor. Ese anillo lleva un devanado interno, y junto con el cable que mides forma, de hecho, un transformador de corriente: el cable es el primario (una sola vuelta), el devanado de la pinza es el secundario (muchas vueltas). La corriente alterna que circula por el cable genera un campo magnético variable en el tiempo, $\Phi(t)$, y ese campo induce una tensión en el secundario según $V = -N \frac{d\Phi}{dt}$. El instrumento conoce la relación de vueltas del transformador, así que convierte esa tensión inducida en una lectura de amperios en el primario. Es el mismo principio que usa un transformador de pared, solo que aquí el primario es el cable que ya tienes instalado.

Esta física explica por qué el dato de "Corriente AC" en la ficha de este multímetro no incluye DC: la inducción de Faraday solo funciona si el campo magnético cambia en el tiempo, y una corriente continua constante genera un campo constante que no induce nada. Para medir amperios en DC con pinza hace falta un sensor de efecto Hall, que es una tecnología distinta y más cara. Si tu proyecto incluye baterías, paneles solares o motores DC, esta pinza no te sirve para la corriente; sí para el voltaje, que mide con las puntas convencionales en AC y DC.

Para que la lectura sea fiable, mete un único conductor dentro de la mordaza, nunca el cable completo de una extensión donde van fase y neutro juntos: en ese caso los campos magnéticos de ambos conductores se cancelan casi por completo y la pinza marcará cero o un valor absurdo. Centra el cable en el núcleo, no lo dejes pegado a un lado, porque la distribución del campo dentro del anillo no es perfectamente uniforme y un descentrado introduce error. Cierra bien la mordaza hasta notar el clic: cualquier resquicio de aire en el núcleo (un entrehierro no deseado) reduce la permeabilidad magnética efectiva y falsea la lectura.

Prueba rápida: toma una regleta con un único electrodoméstico de potencia conocida, por ejemplo un secador de 1800 W a 230 V, que debería consumir unos 7,8 A. Separa el cable de fase de la regleta (sin cortarlo, solo extiéndelo para que entre solo por la mordaza. Abre la pinza, rodea ese único conductor y cierra. Compara la lectura con el cálculo teórico; una desviación grande indica que estás pinzando más de un conductor o que el cable no está centrado.

Esta pinza concreta declara 2000 cuentas, rango automático, TRMS y hasta 600 A en corriente alterna, además de función NCV para detectar tensión sin contacto directo con las puntas, que usa un principio distinto, el acoplamiento capacitivo con el campo eléctrico, no el magnético. Para electricidad doméstica y automotriz donde la corriente es alterna, cubre el caso de uso típico; si tu trabajo incluye DC de potencia, necesitas buscar un modelo con sensor Hall explícito en la ficha.

---

**¿Comparando modelos?** En [Mejor multímetro digital: pinza o puntas y si lleva TRMS](/blog/2026-10-31-mejor-multimetro-digital-pinza-o-puntas-y-si-lleva-trms/) analizo varias fichas de este tipo de producto y qué dato de la ficha decide la compra.
