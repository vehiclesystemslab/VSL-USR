# Reconstruccion selectiva universal

Version de investigacion v0.1.4 (candidata). Vehicle Systems Lab.

Objetivo: identificar una propiedad recuperable, construir su recuperacion y minimizar el coste de medicion sin reconstruir innecesariamente el sistema completo.

El modelo usa mediciones binarias fijas con variables auxiliares desconocidas, repeticiones, costes aditivos y errores individuales acotados. Se eliminan las variables auxiliares mediante una representacion de sindromes. Un trellis representa exactamente las dos clases del objetivo. La misma estructura permite calcular la distancia de separacion, decodificar la propiedad y formular la optimizacion entera de costes sin listar conjuntos minimos.

Ejemplo: 128 entradas de medicion, 2^64 conjuntos minimos de recuperacion, solo 380 estados y 504 arcos del trellis, con cuatro estados como maximo por capa. La anchura puede crecer en otros sistemas. La optimizacion entera general no tiene garantia de tiempo polinomico.

Se incluyen pruebas, codigo, resultados, limitaciones y referencias. No se reivindica una ruptura de RSA, universalidad computacional ni prioridad cientifica acreditada. La contribucion candidata se apoya expresamente en la teoria de codigos, trellises y optimizacion por caminos. El repositorio y la licencia requieren la decision del responsable del laboratorio.

## Motivación científica: de RSA a la reconstrucción selectiva universal

Las preguntas matemáticas que plantean RSA (Rivest-Shamir-Adleman), la factorización de enteros y la recuperación de información motivan el programa de reconstrucción selectiva universal. Reconocemos el trabajo original de Rivest, Shamir y Adleman (1978), [doi:10.1145/359340.359342](https://doi.org/10.1145/359340.359342). La investigación plantea una pregunta más amplia: **¿qué propiedades de un sistema desconocido podemos recuperar exactamente, con qué robustez y a qué coste mínimo, sin reconstruir íntegramente su estado?**

RSA es un criptosistema de clave pública con un propósito criptográfico específico. VSL-USR persigue un objetivo de investigación más amplio: un marco matemático para recuperar propiedades en diferentes ámbitos tecnológicos, con resultados exactos iniciales para catálogos fijos de mediciones lineales binarias. Sus posibilidades de aplicación abarcan sensores, telemetría, sistemas distribuidos y comunicaciones. La diferencia es de alcance científico y potencial de aplicación, no de superioridad matemática ni criptográfica. Las conexiones con la aritmética no lineal y la criptografía siguen abiertas en G13; no se reivindican mejoras de la factorización de RSA ni de su seguridad criptográfica.

**Palabras clave:** reconstrucción selectiva universal, RSA (motivación), factorización de enteros (motivación), criptografía, problemas inversos, contracción estructural, teoría de códigos, recuperación robusta, costes óptimos de medición.

## Diferencia frente al estado del arte

La observabilidad funcional ya estudia la recuperacion de propiedades sin reconstruccion completa. Los codigos correctores de funciones y de proteccion desigual ya proporcionan robustez selectiva. Los trellises y la optimizacion por caminos son herramientas establecidas. VSL-USR integra estas ideas para un catalogo fijo de mediciones binarias con auxiliares desconocidos: identificar, recuperar y minimizar el coste de las repeticiones mediante una misma representacion estructural.

En la familia modular K7, el coste selectivo optimo es 21r frente a 27r de la repeticion de triangulos para recuperar el mismo bit con igual tolerancia a errores: ahorro del 22,22 %. La comparacion con la reconstruccion completa (r(63r+1)/2) protege distintas cantidades de informacion. La compresion de 2^64 conjuntos minimos a 380 estados evita su enumeracion explicita, pero no demuestra superioridad frente a otros algoritmos compactos. No se reivindica prioridad cientifica ni eficiencia universal. Vease COMPARISON.md para las condiciones y referencias.


## Aporte tecnológico

Optimizar la adquisición de información antes de adquirirla: determinar qué lecturas son necesarias para recuperar una propiedad definida, cuántos errores admite el diseño y cuál es el coste mínimo de medición. Esta síntesis puede orientar a desarrolladores de IoT, telemetría binaria, redes distribuidas, sistemas de almacenamiento y monitorización industrial. Por ejemplo, se puede evaluar una paridad global a partir de lecturas de precio distinto, sin exigir la reconstrucción del estado completo. El ejemplo de tres bits en TECHNOLOGY.md se ejecutó con el código existente y recupera la paridad con un error y coste óptimo de nueve unidades sintéticas.

Se investigarán los beneficios de ahorro de lecturas, tráfico, energía, tiempo y memoria; no son mejoras de campo demostradas. Se necesita verificar que el sistema real satisface las hipótesis binarias, de estado fijo, catálogo conocido y errores individuales acotados. Las métricas de coste de medición no se equiparan a rendimiento informático, privacidad ni seguridad operacional.

## Investigación en curso

Los fundamentos G00-G09 se conservan en su alcance demostrado, con evidencia reproducible G06/G09. Los siguientes gates son propuestas abiertas: G10 comparación justa de métodos y recursos; G11 condiciones estructurales de compacidad y ordenación; G12 múltiples objetivos; G13 extensiones a otros cuerpos, modelos no lineales y continuos; G14 errores persistentes, adaptación y dinámica; G15 piloto tecnológico autorizado; G16 contraste bibliográfico y revisión independiente. ROADMAP.md define el objetivo, criterio de cierre y clasificación de cada uno. Los futuros gates no bloquean la publicación de la versión de investigación actual.

Citación: utilizar CITATION.cff y la versión específica del proyecto, reconocer las fuentes matemáticas previas y distinguir las nuevas contribuciones de sus fundamentos. La autoría individual y la licencia deben confirmarse; no se promete prioridad ni citas futuras.
