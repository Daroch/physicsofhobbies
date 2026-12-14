---
title: "10000A de pico: qué dice de verdad esa cifra de tu arrancador"
pubDate: 2026-12-12
description: "Entiende qué significa realmente esa cifra de amperios de pico y por qué no es lo mismo que la corriente que sostiene el arranque."
category: "electrónica"
image: "/images/blog/2026-12-12-10000a-de-pico-la-fisica-que-arranca-un-diesel-de-10l.jpg"
tags: ["ciencia", "hobbies", "divulgación"]
amazonUrl: "https://www.amazon.es/dp/B0GVHK2FFL?tag=physicsofhobbies-21"
productName: "Arrancador de Baterias de Coche 10000A 12V para Todo Gas o 10L"
---

Tienes el coche parado una mañana de enero, la batería agotada por el frío, y el motor diésel necesita girar el cigüeñal contra una compresión mucho más alta que la de un gasolina. Conectas unas pinzas de arranque y esperas que el aparato entregue lo que promete. La cifra que lees en la caja —10000A— es lo primero que miras y, como verás, lo que menos te dice sobre si va a funcionar.

Un motor de arranque no es una carga constante: en el instante en que el motor eléctrico está parado y empieza a moverse, consume una corriente mucho mayor que cuando ya gira a régimen. Esa punta inicial es lo que se conoce como corriente de pico, y dura típicamente una fracción de segundo. La ley de Ohm explica por qué esa corriente puede ser tan alta: $I = V / R$. Con el rotor parado no hay fuerza contraelectromotriz que se oponga a la tensión aplicada, así que la corriente solo la limita la resistencia del bobinado, que es muy baja. Un motor diésel, al tener mayor compresión que uno de gasolina, exige más par para hacer girar el cigüeñal, y eso se traduce en una demanda de corriente de pico más alta y sostenida durante más tiempo. Por eso la cilindrada que declara el fabricante es más útil que el amperaje: es una forma indirecta de decir cuánta corriente puede sostener el aparato sin que la tensión se desplome. Y por eso mismo un diésel y un gasolina de igual cilindrada no deberían compartir cifra.

Lo que casi nadie revisa es la diferencia entre el amperaje de pico anunciado y el amperaje que el arrancador puede mantener de forma continua, porque ahí es donde falla un arranque en condiciones reales de frío extremo o batería muy descargada. Si tu ficha no especifica corriente continua ni duración del pulso, esa es información que falta y que conviene tener en cuenta antes de confiar en el aparato para un diésel grande. Revisa también el calibre de los cables de las pinzas: una resistencia extra ahí, por fina que parezca, provoca una caída de tensión ($V = I \times R$) que te resta exactamente los amperios que necesitas en el peor momento.

**Prueba rápida:**
1. Con el arrancador cargado y desconectado del coche, mide la tensión en las pinzas con un multímetro: debería marcar cerca de 12V en vacío.
2. Conéctalo a la batería del coche (respetando polaridad) y arranca el motor.
3. Observa cuántos segundos tarda en arrancar: si el motor gira cada vez más lento antes de prender, el arrancador está cediendo bajo carga.
4. Repite la medición de tensión en las pinzas justo durante el intento de arranque si tu multímetro tiene función de registro: una caída brusca por debajo de 9-10V indica que la corriente de pico real está por debajo de lo necesario.

Este arrancador declara 10000A de pico y la misma cilindrada, hasta 10L, para gasolina y para diésel. Esa coincidencia es la señal a vigilar: las fichas que separan los dos combustibles dan al diésel bastante menos, porque pide más corriente para girar. No existe una norma común para la corriente de pico, así que esos 10000A no se pueden comparar con los de otra marca. Su ficha tampoco detalla la corriente continua ni la duración máxima del pulso, así que si vas a usarlo en arranques repetidos o en frío severo, conviene comprobar esos datos por otra vía antes de depender de él en una emergencia real.

---

**¿Comparando modelos?** En [Arrancador de baterías con compresor: cuál arranca tu motor](/blog/2026-11-20-arrancador-de-baterias-cilindrada-y-compresor-segun-ficha/) analizo varias fichas de este tipo de producto y qué dato de la ficha decide la compra.
