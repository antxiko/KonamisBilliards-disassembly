# Curiosidades

## Hallazgos

Cosas que aparecieron al leer el código instrucción a instrucción y que no
caben en ninguna de las otras páginas. Casi todas son de la misma familia:
alguien apurando bytes con mucho oficio.

### Tres bytes puestos con dos escrituras

Cuando el marcador se desborda, el juego lo clava en 999999. Los seis nueves
son tres bytes en BCD, y ponerlos cuesta esto:

    ld bc,09999h
    ld (0e040h),bc
    ld (0e041h),bc

Dos escrituras de dos bytes **solapadas** para dejar tres bytes a 0x99. La
segunda pisa el byte alto de la primera con el mismo valor. Sale a un byte de
código por byte escrito, contra los nueve que costaría hacerlo a mano.

### Dos incrementos en vez de dos comparaciones

El intérprete de listas de texto (0x472E) tiene que reconocer dos marcas: 0xFF
para terminar y 0xFE para cambiar de destino. Lo normal serían dos `cp` con sus
dos saltos. Lo que hay es:

    ld b,a
    inc b
    ret z          ; era 0xFF
    inc b
    jr z,L_4730    ; era 0xFE

Se copia el byte a B para no perder A, y se incrementa: 0xFF más uno da cero y
enciende el flag, y otro incremento hace lo mismo con 0xFE. Dos marcas
reconocidas con dos instrucciones de un byte.

### El parpadeo no tiene variable: mira la pantalla

Mientras hay bolas en la mesa, el rótulo 1P o 2P del jugador que tiene el turno
parpadea. No hay ninguna bandera que diga si ahora mismo está puesto o quitado.
Lo que hace 0x4858 es **leer de la VRAM** el tile que hay en esa posición: si
está vacío lo pinta, y si hay algo lo borra.

La propia pantalla hace de memoria. Y como solo entra un cuadro de cada
treinta y dos —los cinco bits de abajo del contador de cuadros a cero—, el
parpadeo sale a algo más de medio segundo por lado.

### El bit que dice "esto va en serio"

0xE002 guarda tres cosas en tres bits, y la del bit 6 es la más útil de todas:
dice si hay una partida de verdad.

Con ese bit a cero no se puntúa (0x4786 se marcha de la rutina del marcador
nada más mirarlo) y no suena nada (0x5BC7 hace lo mismo con la de pedir
sonidos). Es exactamente el estado en el que corre la demostración, que por eso
juega en silencio y sin sumar. Y de paso, el mismo bit decide de qué puerto de
joystick se lee: siempre el 1, o el del jugador que tenga el turno.

Un bit, tres consecuencias, y las tres coherentes.

### Nadie se queda mirando la mesa para siempre

Mientras se apunta corre un reloj en 0xE202 que solo avanza cuando el contador
de cuadros vale cero, o sea **un cuadro de cada 256**. Cuando llega a cero, la
tacada se da por perdida.

Como el contador se pone a cero con cualquier tecla y luego cuenta 256 pasadas,
la cuenta atrás entera son 65.536 cuadros: más de veinte minutos sin tocar
absolutamente nada. Está pensado para una máquina que se queda encendida, no
para meter prisa.

### El teclado se disfraza de joystick a base de rotaciones

Las seis entradas del juego —cuatro direcciones y dos botones— se leen del
joystick por el PSG y del teclado por la BIOS, y **las dos cosas valen siempre
a la vez**: no hay que elegir, se juntan con un `or`.

Para que se puedan juntar, los bits del teclado tienen que caer en las mismas
posiciones que los del joystick, y eso se consigue con cinco rotaciones
encadenadas que van dejando cada tecla en su sitio. Simulando el código tecla a
tecla, el reparto es este:

| tecla | hace de |
|---|---|
| flechas | las cuatro direcciones |
| ESPACIO | botón de tiro |
| SELECT | segundo botón |

Y ninguna otra tecla de las dos filas que se leen produce nada.

### La fase da la vuelta a las cien

El número de fase (0xE051) sube en BCD con `add a,001h` y `daa`, y no hay nada
que compruebe si se ha desbordado. Al pasar de 99 vuelve a 00 y el marcador
sigue como si nada.

## Preguntas abiertas

Lo que este desensamblado **no** cierra. El binario está explicado byte a byte,
pero eso no es lo mismo que haberlo comprobado todo.

### Nada de esto se ha visto corriendo

Todo lo que dicen estas páginas sale de leer el código, de simularlo o de
dibujar sus datos. **No hay ni una medida hecha en un emulador ni en una máquina
real.** Lo que sí se ha comprobado, y cómo:

- La raíz cuadrada de 0x5376, ejecutada sobre los 65.536 valores de entrada
  posibles.
- El reparto de teclas de 0x410F, simulando las rotaciones tecla a tecla.
- Las cuatro tablas trigonométricas, comparadas contra su fórmula.
- Las direcciones de pantalla que se citan, contra el operando real de la
  instrucción que las carga.
- Los dibujos: las rutinas de carga y los dos intérpretes, reejecutados sobre
  una VRAM vacía. Que la mesa salga bien es una comprobación fuerte, pero es de
  los dibujos, no del juego.

Queda por delante lo evidente: jugar y ver si el juego se comporta como aquí se
dice.

### Cuatro bytes sin dueño

En 0x4462 hay esto:

    00 80 40 C0

Ninguna instrucción los referencia, y la secuencia de bytes de su dirección no
aparece en toda la ROM, así que tampoco los alcanza ningún puntero. El código
del menú salta por encima de ellos.

Los cuatro valores tienen pinta de ser algo —cero, un cuarto, media y tres
cuartos de vuelta, o los cuatro cuadrantes— pero eso es una impresión, no una
lectura. Qué eran, no se sabe.

### Un sprite de más

El cartucho copia 288 bytes a la tabla de patrones de sprite, que dan para nueve
dibujos de 16×16, pero solo hay ocho de verdad: la bola blanca, las seis
numeradas y el punto de la mira. El noveno se sale por el final y cae sobre los
colores comprimidos de la mesa, así que es ruido.

No hay forma de saber desde el binario si la cuenta redonda es intencionada
—copiar 0x120 bytes es más cómodo que copiar 0x100— o si en algún momento hubo
un noveno dibujo.

### Una escritura repetida

En 0x5962 el mismo valor se escribe dos veces seguidas en el mismo sitio:

    ld (ix+002h),a
    ld (ix+002h),a

Tres bytes que no cambian nada. Tiene toda la pinta de un resto de una edición,
pero eso tampoco se puede afirmar leyendo el binario.

### El reloj de abandono

La cuenta atrás de 0xE202 da, echando la cuenta, algo más de veinte minutos sin
tocar una tecla antes de dar la tacada por perdida. La cuenta está clara en el
código; lo que no se ha hecho es esperar los veinte minutos para verlo.
