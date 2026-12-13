# Juego del Ahorcado

Proyecto Integrador: *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

## Integrantes

- Angel Gabriel Astudillo Ariadel

## Fecha

11/12/2026

## Objetivo del sistema

Desarrollar un juego del ahorcado en Python, jugado por consola, que permita al usuario aprender nuevas cosas relacionadas con la programación. El proyecto aplica estructuras lógicas como (condicionales y bucles), funciones, listas, tuplas y librerías, y se apoya con diagramas de funcionalidad y de arquitectura de software.

## Funcionalidades

- Muestra el título del juego y sus reglas al iniciar.
- Mezcla de forma aleatoria una lista de palabras (librería `random`) y las juega una por una.
- Oculta la palabra con guiones bajos y va descubriendo las letras acertadas.
- El jugador tiene 6 intentos por palabra.
- Valida la entrada: solo se acepta una letra del alfabeto, sin números ni caracteres especiales.
- Si la letra está en la palabra, la descubre sin quitar intentos.
- Si la letra no está, descuenta un intento y avisa cuando quedan 3, 2 o 1.
- Si el jugador repite una letra, se lo indica y no pierde intentos.
- Si completa la palabra, gana y pasa a la siguiente.
- Si se agotan los intentos, pierde, se muestra la palabra correcta y el juego termina.

## Cómo ejecutarlo

Requiere Python 3 instalado.

```
python ahorcado.py
```

También puede ejecutarse desde Spyder abriendo el archivo y presionando F5.

## Estructura del repositorio

| Archivo | Contenido |
|---|---|
| `ahorcado.py` | Código completo del juego |
| `diagrama_flujo.png` | Diagrama de funcionalidad |
| `diagrama_arquitectura.png` | Diagrama de arquitectura de software |
| `README.md` | Descripción del proyecto |

## Organización del código

- `palabras`: lista con las palabras del juego.
- `reglas`: tupla con las reglas que se muestran al jugador.
- `mostrar_reglas()`: imprime el título y las reglas.
- `jugar(palabra)`: juega una palabra y devuelve `True` si el jugador gana o `False` si pierde.
- Programa principal: mezcla la lista y recorre las palabras con un ciclo `for`.

## Relación con el impacto de la tecnología

El juego es un ejemplo de cómo la tecnología puede apoyar el aprendizaje autónomo: una herramienta sencilla permite repasar vocabulario de forma entretenida y sin necesidad de un docente presente. Este enfoque se desarrolla con más detalle en el documento del proyecto.
