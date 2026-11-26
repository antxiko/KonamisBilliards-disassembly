# Por dentro

## Empezar

Este repositorio contiene un **desensamblado comentado** de Konami's Billiards
para MSX (Konami, 1984, cartucho RC-706). Todo lo que hay aquí sale del binario
y se puede volver a generar desde él.

### Lo que hace falta

- **Python 3** (sin paquetes de terceros)
- **pasmo**, para reensamblar
- **z80dasm**, que solo se usa para los mnemónicos
- la imagen del cartucho, que este repositorio **no distribuye**

La ROM va en la raíz, como `billiards.rom`. Son 16384 bytes exactos:

    sha256  38741612e0b20e39dfd834106a3d5ef5a24c06fb947a104c044f1cdd269c46d9

`make comprueba` lo verifica.

### La prueba que importa

    make verify

Esto reensambla el listado con pasmo y compara el resultado con la ROM
original, byte a byte. Si sale `OK: reproducible byte a byte`, el desensamblado
no se ha inventado nada: es el mismo cartucho escrito de otra forma.

### Lo demás que se puede correr

    make            # el ciclo entero: listado, notas, verify, sanity y tests
    make listado    # regenera src/billiards.asm desde el trazado y las notas
    make sanity     # las comprobaciones que el reensamblado NO cubre
    make test       # los tests
    make densidad   # cuántos comentarios lleva cada rutina
    make imagenes   # rehace los dibujos de docs/imagenes desde la ROM
    make web        # regenera el sitio

`make sanity` es la que vigila lo que un reensamblado correcto puede esconder:
que unos datos se estén leyendo como código. Los bytes salen iguales de todas
formas, porque no cambian; lo único que cambia es lo que decimos de ellos.

### Cómo está montado

    src/billiards.asm       el listado, GENERADO — no se edita a mano
    src/billiards.notes     las anotaciones, ancladas a dirección
    src/billiards.entries   los puntos de entrada que no se deducen solos
    src/billiards.nocode    los tramos que no son código
    tools/                  el trazador, el generador y las comprobaciones
    docs/                   este sitio

El listado **no se edita**: se edita el `.notes` y se vuelve a generar. Cada
anotación va anclada a una dirección, así que sobrevive a un retrazado y no se
descoloca si algo se mueve.

Las directivas del `.notes` son cinco: `L` pone nombre y descripción a una
etiqueta, `C` cuelga un comentario de una instrucción, `B` mete una cabecera de
bloque, `D` declara un rango de datos con su nombre y `F` dice de cuántos bytes
son las filas de una tabla.

### Los dibujos

    make imagenes

No hay ni una captura de pantalla en este sitio. `tools/graficos.py` repite,
instrucción a instrucción, las rutinas de carga del cartucho y sus dos
intérpretes de dibujo sobre una memoria de vídeo vacía, y luego revela esa VRAM
como la revelaría el VDP. No hace falta emulador, y que la mesa salga bien es
la mejor prueba de que las rutinas se han leído bien.

## El cartucho

Dieciséis kilobytes en la página 1 del MSX, de 0x4000 a 0x7FFF. El juego ocupa
8.115 bytes: de 0x5FB3 en adelante son 8.269 bytes de 0xFF seguidos, relleno del
chip que ninguna instrucción lee.

### Los dieciséis bytes de la cabecera

    41 42 5F 40 00 00 00 00 00 00 00 00 00 00 00 00
    A  B  INIT=0x405F

`AB` es la firma que busca la BIOS al arrancar, y detrás van cuatro punteros. Este
cartucho solo declara el primero, INIT; los otros tres —STATEMENT, DEVICE y
TEXT— están a cero.

### Lo que el INIT deja montado

0x405F hace, por este orden:

1. Instala `jp 0x4034` en el gancho **H.KEYI** (0xFD9A), que es al que la BIOS
   llama en cada interrupción.
2. Pone la pila en 0xE400 y borra los 4 KB de 0xE000 a 0xEFFF.
3. Programa los ocho registros del VDP y borra los 16 KB de VRAM.
4. Carga los cuatro juegos de dibujos: el logotipo de Konami, los tiles de la
   mesa, la fuente y el rótulo grande del título.
5. Se mete en `jr $` (0x409E) y **no sale nunca**.

A partir de ahí el hilo principal no hace nada. El juego entero corre dentro de
la interrupción, que es lo normal en los cartuchos de Konami de esta época.

### La pantalla

SCREEN 2 con la tabla de registros de 0x46BE:

| tabla | dirección |
|---|---|
| nombres | 0x3800 |
| patrones | 0x2000, en tres tercios de 0x800 |
| colores | 0x0000, también en tres tercios |
| atributos de sprite | 0x3B00 |
| patrones de sprite | 0x1800, de 16×16 |

En SCREEN 2 el generador de caracteres son tres tablas independientes, una por
cada tercio de la pantalla, y por eso casi todas las cargas del cartucho repiten
la misma copia tres veces sumando 0x800. La excepción es el rótulo grande del
título (0x5766), que solo se carga en el primer tercio: es donde caen sus dos
filas.

### Los dos intérpretes de dibujo

Casi nada se copia a pelo. Hay dos formatos, y los dos aparecen por todo el
cartucho.

**Formato A**, que lee 0x472E: dos bytes de destino en VRAM y detrás los
números de tile, con 0xFE para cambiar de destino y 0xFF para terminar. Lo usan
todos los rótulos de texto.

Tiene un detalle bonito: la misma lista sirve para pintar y para borrar. Entrando
por 0x472A en vez de por 0x472E, lo único que cambia es que C vale 0x00 en lugar
de 0xFF, y abajo hay un `and c` que convierte cada tile en un cero. El parpadeo
del menú son las dos entradas de la misma rutina sobre la misma lista.

**Formato B**, que lee 0x4969: una tira de órdenes donde el bit 7 separa los dos
casos. Con el bit puesto, los siete de abajo dicen cuántos bytes literales
vienen; sin él, cuántas veces se repite el byte que sigue. 0x00 cierra el bloque
y 0xFF dice que viene otro destino. Con eso van comprimidos el logotipo de
Konami, los colores de la mesa y el plano de la mesa entera.

### Las letras son suyas

Los 48 glifos de 0x4136 se cargan en los tiles 0x30 a 0x5F, y esos números son
exactamente el ASCII de los caracteres que dibujan: los dígitos, unos cuantos
símbolos y las mayúsculas.

![La fuente](../imagenes/fuente.png)

Por eso las listas de texto del cartucho escriben las palabras tal cual, en
ASCII, sin tabla de conversión de por medio. En el hueco donde el ASCII tiene la
barra, el corchete y los guiones (0x5C a 0x5F) hay cuatro dibujos propios: los
dos tiles del cursor del menú, un rombo y una bola rellena, que son los que
pintan los intentos y las bolas de reserva del marcador.

### Los dibujos de la mesa

![Los tiles de la mesa](../imagenes/tiles.png)

Los 59 tiles de la mesa se copian tal cual desde 0x4A70, pero sus colores vienen
comprimidos aparte en 0x4C40. Y ahí hay un solape deliberado: **los ocho
primeros bytes del bloque de colores son también los ocho últimos de la copia de
patrones**. Konami empalmó las dos tablas para ahorrar ocho bytes.

Hay un segundo solape, y este más raro. Los patrones de sprite se copian desde
0x4B30, que está dentro de los tiles de la mesa: **las bolas y los dibujos del
paño son los mismos bytes leídos de dos maneras**.

![Los sprites](../imagenes/sprites.png)

Se copian 288 bytes, que dan para nueve sprites de 16×16, pero solo ocho son
dibujos de verdad: la bola blanca, las seis numeradas y el punto de la mira. El
noveno se pasa del final y cae sobre los colores comprimidos de la mesa. No lo
usa nadie.

### Las bolas no son redondas, y por eso se ven redondas

![Las bolas con el píxel cuadrado y con el del MSX](../imagenes/bolas_aspecto.png)

Midiendo los propios patrones, el dibujo de una bola ocupa **diez píxeles de
ancho por doce de alto**. Con el píxel cuadrado de un monitor de hoy —la fila de
arriba— eso es un óvalo, y se nota.

Diez y doce son píxeles **de pantalla**. El registro 1 del VDP sale de 0x46BE y
vale 0xE2: el bit 1 puesto pide sprites de 16×16, y el bit 0 a cero deja
**MAG = 0**, sin magnificar. Magnificado, cada píxel del patrón cubriría dos de
pantalla y las cifras de arriba habría que doblarlas.

La fila de abajo es el mismo dibujo con cada píxel pintado **cinco de ancho por
cuatro de alto**, que es la proporción que se le atribuye al píxel de un MSX en
un televisor de la época. Los 10×12 pasan a ser 50×48: redondos, con un 4 % de
diferencia.

La proporción que dejaría las bolas *exactamente* circulares es 12/10, o sea
**6:5**, que cae entre las dos cifras que se citan de costumbre para el píxel
del MSX. Eso sí sale del cartucho; cuánto vale de verdad el píxel de un MSX
depende del televisor, y el binario no lo dice.

La imagen la dibuja `tools/graficos.py` desde los bytes de la ROM.

#### Y el código, ¿lo tiene en cuenta?

**No. La física trabaja 1:1**, y se puede señalar con el dedo:

- `busca_choques` (0x4F25) hace la primera criba con `cp 00Ch` sobre la
  diferencia de Y **y el mismo `cp 00Ch`** sobre la de X: doce píxeles en los
  dos ejes;
- `resuelve_el_choque` (0x4F63) confirma con Pitágoras, y trata las dos
  componentes con las mismas instrucciones —el mismo desplazamiento de cuatro
  bits, el mismo cuadrado— antes de sumarlas;
- `calcula_el_tiro` (0x4CA8) saca la distancia al punto de mira igual, dY y dX
  al cuadrado y la raíz;
- `saca_la_pendiente_del_vector` (0x5430) divide las dos componentes por 32 y
  compara, sin favorecer a ninguna;
- y las tablas de seno y coseno son las de un espacio isótropo.

O sea que las bolas se ven redondas y se comportan como si el espacio fuera
cuadrado. En la práctica eso quiere decir que **una bola cubre más distancia
real por píxel en vertical que en horizontal**, y que un ángulo de 45° en el
código no se ve como 45° en la pantalla. Es la solución de la época, y es la
barata: corregir la proporción costaría una multiplicación por cada eje en cada
choque.

Lo apuntó [theNestruo](https://github.com/theNestruo) en la primera issue de
este repositorio.

### Cuatro sprites por línea

El TMS9918 tiene **treinta y dos sprites** en su tabla de atributos —aquí en la
VRAM 0x3B00, que es lo que pide R5 = 0x76—, pero solo dibuja **cuatro por línea
de barrido**. Del quinto en adelante los descarta en esa línea y enciende su
bandera de quinto sprite. La X no interviene: un sprite cuenta en una línea si
esa línea cae dentro de su casilla, y con 16×16 y MAG = 0 la casilla son
dieciséis líneas, de la Y+1 a la Y+16. Dieciséis, no las doce que mide el dibujo
de una bola.

Billiards gasta ocho de las treinta y dos entradas: la bola blanca, las seis
numeradas y la mira.

#### El triángulo de salida cabe justo

![El triángulo de salida, con la casilla de cada sprite y la cuenta por línea de barrido](../imagenes/sprites_por_linea.png)

Las ocho posiciones de arranque están en 0x461F, cuatro bytes cada una (Y, X,
patrón, color). Contando las casillas enteras:

| líneas | sprites | cuáles |
| --- | --- | --- |
| 97-104 | 1 | la 4 |
| 105-112 | 2 | la 2 y la 4 |
| 113-120 | **4** | la blanca, la 1, la 2 y la 5 |
| 121-128 | **4** | la blanca, la 1, la 3 y la 5 |
| 129-136 | 3 | la 3, la 6 y la mira |
| 137-144 | 2 | la 6 y la mira |

Máximo cuatro, nunca cinco. Y por los pelos: la casilla de la 4, que sale en
Y=0x60, acaba en la línea 112, justo donde empiezan las de las tres que salen en
Y=0x70. **Un píxel** rompe el reparto: la 3, que sale en Y=0x78, subida una sola
línea ya pone cinco sprites en la 120.

En la imagen, cada bola lleva marcada su casilla de 16×16 —el cuadrado a rayas,
que es lo que mira el VDP— y la columna de la derecha cuenta línea a línea
cuántos sprites la tocan, con la cifra al lado; las líneas en las que la cuenta
llega a cuatro salen en rojo. La dibuja `tools/sprites_por_linea.py` desde los bytes de la ROM, y el
mismo programa cuelga de `make sanity`: si alguna de estas cifras dejara de salir
del binario, el `make` se pondría rojo.

#### En partida se pasa, y no hay manera de evitarlo

El centro de una bola solo puede estar entre Y=0x3E y Y=0xA1 —los dos `sub` de
`mueve_una_bola`, el `sub 03Eh` de 0x4ED4 y el `sub 064h` de 0x4ED6—, así que las
casillas de las siete bolas viven en 115 líneas, de la 63 a la 177. Y entre las
siete miden 7 × 16 = 112. Sobran tres líneas: que dos casillas se solapen no es
la excepción, es lo que pasa siempre. Con cinco solapadas el VDP dibuja cuatro y
se traga la quinta.

El cartucho no lo evita. Lo que hace es que la que se pierda no sea siempre la
misma. `refresca_los_sprites` (0x463F) vuelca las ocho entradas a la VRAM en dos
grupos de cuatro, y **el bit 0 del contador de cuadros decide qué grupo va
primero**:

- el contador es 0xE003, y `avanza_el_juego` lo sube con el `inc (hl)` de 0x433A,
  una vez por interrupción;
- el `rra` de 0x4651 lleva ese bit 0 al acarreo y elige con qué mitad se empieza;
- el `rr c` de 0x465E lo vuelve a sacar para la segunda mitad, que es la otra.

Cuadro par, el orden en la tabla de atributos es blanca-1-2-3-4-5-6-mira; cuadro
impar, 4-5-6-mira-blanca-1-2-3. Como el VDP se queda con los cuatro primeros de
la lista que toquen la línea, la que se pierde cambia en cada cuadro.

Un ejemplo. Si en una línea coinciden la blanca, la 1 y la 2 —del primer grupo—
con la 4 y la 5 —del segundo—, el cuadro par dibuja blanca, 1, 2 y 4, y se traga
la 5; el impar dibuja 4, 5, blanca y 1, y se traga la 2. Ninguna desaparece del
todo: las dos **parpadean**, a 25 Hz en un MSX PAL y a 30 Hz en uno NTSC.

El cartucho nunca llega a mirar la bandera de quinto sprite. Lee el registro de
estado del VDP tres veces —en 0x4035, 0x405A y 0x409A— y las tres tira el valor:
le sirve para reconocer la interrupción, no para enterarse de lo que se ha
perdido.

### El plano de la mesa

La mesa no se guarda como una pantalla de 768 tiles. En 0x4C59 hay una tira de
grupos, y cada grupo es un número seguido de un bloque en formato B: el número
dice cuántas filas seguidas llevan ese mismo dibujo. La rutina que lo despliega
(0x4A39) va pintando el bloque y bajando de 32 en 32 desde la fila 7, y recarga
el puntero en cada vuelta porque el intérprete se lo deja al final. Un cero
cierra el plano.

Son siete grupos que cubren dieciséis filas, de la 7 a la 22, en 79 bytes.

### La marca que no está

Manuel Pazos descubrió que los cartuchos de Konami de esta época esconden al
final de la ROM su número de catálogo RC-7xx y el título del juego en katakana.
En este no está: no hay un solo `RC-7` en ASCII en los 16 KB, y el final del chip
son 0xFF hasta arriba.

El RC-706 con el que se conoce este cartucho sale del catálogo, no del binario.

## El código

5.343 bytes de código y 11.041 de datos. El hilo principal está parado en un
`jr $` desde el arranque, así que todo lo que sigue pasa dentro de la
interrupción del VDP, cincuenta veces por segundo.

### La interrupción

0x4034 hace cuatro cosas en este orden: reconoce el VDP —que es lo que baja la
señal—, da un paso al reproductor de sonido, mira el cerrojo de 0xE005 y, si
está libre, lee los mandos y corre un paso del juego.

El cerrojo importa. Antes de meterse en el paso del juego, la rutina hace `ei`:
**abre las interrupciones mientras trabaja**. Si el paso se pasa de cuadro —y la
física de siete bolas se pasa— la interrupción siguiente entra, ve el cerrojo
echado y se marcha sin hacer nada más que atender al sonido. La música no se
entrecorta aunque el juego vaya justo.

### Dieciséis estados y una tabla que no tiene puntero

El paso del juego (0x4337) incrementa el contador de cuadros y despacha por
0xE000, el estado, que va de 0 a 15.

El despachador (0x40A0) no recibe la dirección de la tabla. Hace `pop hl` para
quedarse con **su propia dirección de retorno** y la usa de base, así que la
tabla de dieciséis palabras va pegada justo detrás del `call` que lo invoca, y
no se vuelve nunca a él. Termina en `jp (hl)`.

Hay tres tablas así en el cartucho: la de los dieciséis estados detrás del
`call` de 0x434D, la de las tres fases del recuento detrás del de 0x5ACA y la de
los cuatro pasos de la demostración detrás del de 0x5EB6.

Los estados hacen lo que se espera: el 0 al 7 son la pantalla del título y el
menú, el 8 confirma la selección, el 9 saca bola, el 10 monta la mesa, el 11 es
la tacada, el 12 la decide, el 13 cambia de jugador, el 14 espera tras el GAME
OVER y el 15 celebra la mesa limpia. El estado 3 es un paso muerto: su entrada en
la tabla apunta a la instrucción que solo incrementa el estado.

### El registro de una bola

La mesa son ocho registros de dieciséis bytes desde 0xE100:

| byte | qué es |
|---|---|
| +0 | 0xFF mientras la bola sigue en el paño |
| +1 | la energía que le queda; a cero, está parada |
| +2 | el ángulo con el que va |
| +3 y +4 | la Y en 16 bits, con la parte entera en el +4 |
| +5 y +6 | la X en 16 bits, con la parte entera en el +6 |
| +7 y +8 | la velocidad Y, con signo |
| +9 y +10 | la velocidad X |
| +11 y +12 | número de patrón de sprite y color |
| +13 y +14 | el frenado, repartido por componentes |
| +15 | con qué bola chocó la última vez |

La posición está en punto fijo de 8.8, y el byte entero cae justo donde el
volcado de sprites lo va a leer: mover una bola es sumar dos palabras de 16 bits
a otras dos, y el sprite se entera solo.

Los cuatro bytes que el VDP necesita —el +4, el +6, el +11 y el +12— los vuelca
0x466D de un tirón por el puerto de datos, aprovechando que el VDP
autoincrementa. Y el orden de los dos grupos de cuatro bolas se alterna con el
bit 0 del contador de cuadros, que es el truco de siempre contra el límite de
sprites por línea del TMS9918.

### La física, tres rutinas

**Mover** (0x4E6B) suma la velocidad a la posición y mira si se ha salido: la
mesa va de X=0x14 a X=0xD8 y de Y=0x3E a Y=0xA1. Si se ha salido por donde hay
banda, la refleja —posición menos el doble de lo que se pasó— y le da la vuelta a
esa componente de la velocidad. Si se ha salido por donde hay tronera, va a la
rutina que la emboca.

**Chocar** (0x4F25) recorre las otras seis bolas con una criba barata: si las dos
coordenadas se diferencian en menos de doce píxeles, hay contacto posible.
Entonces 0x4F63 mide la distancia de verdad, con los dos cuadrados sumados
comparados contra 0x9000, que a esa escala son los mismos doce píxeles.

**Frenar** (0x53DD) entra una vez de cada ocho cuadros: quita 3 a la energía y
le suma a cada componente de la velocidad el frenado del +13 y el +14, siempre
con el signo contrario al del movimiento. Como esos dos bytes son las
componentes del vector unidad escaladas a 24/256, la bola frena en su propia
línea y no se tuerce al pararse.

### Cómo se reparte un choque

Si las dos bolas ruedan, el cartucho **se intercambia las velocidades** y ya
está (0x5192): el choque frontal entre masas iguales, resuelto sin una sola
multiplicación.

Si una estaba parada, entonces sí hay cuenta. Se mide el ángulo de la recta que
une los dos centros, se compara con el ángulo con el que llegaba la bola y esa
diferencia —saturada a 0x3C, casi un ángulo recto— entra en la tabla de cosenos:
la parte del movimiento que cae sobre la línea de centros se cede, la
perpendicular se queda. La que golpea sale por la perpendicular, y para eso las
dos componentes se cruzan al escribirlas, que es girar el vector noventa grados
sin tocarlo.

### Direcciones sin senos ni cosenos

Una dirección no se guarda como un ángulo, sino como una **pendiente dentro de
un octante** más dos bits de espejo. La rutina de 0x5430 coge las dos
componentes de la velocidad, se queda con los valores absolutos, apunta en
0xE1A2 hacia dónde iba cada una, divide las dos entre 32 y compara: la mayor es
el divisor y la menor el dividendo, así que el cociente cae siempre entre 0 y
255 y basta con tablas de 256 entradas.

Hay cuatro, todas comprobadas contra su fórmula con error máximo de 1:

| tabla | qué guarda |
|---|---|
| 0x539C | 65 valores de 255·cos, para el reparto del choque |
| 0x54E6 | 256 valores de 255·sin(atan(p)) |
| 0x55E6 | 256 valores de 255·cos(atan(p)) |
| 0x56E6 | 64 valores de atan, en 1/256 de vuelta |

La de 0x539C se lee dos veces, con el índice y con su complemento a 0x40, y de
ahí salen el seno y el coseno con una sola tabla. Y al montar el ángulo final,
los dos bits de espejo se combinan con la **paridad**: un `and a` sobre 0xE1A2 y
un `jp pe`, porque negar el ángulo hace falta cuando está reflejado uno solo de
los dos ejes.

### Una raíz cuadrada de doce bytes

0x5376 saca la raíz de HL restando impares: 1, luego 0, luego 2 y 2, luego 4 y 4…
y devuelve cuántas vueltas aguantó. Pasada por los 65.536 valores posibles,
devuelve exactamente `round(sqrt(n))`, la raíz redondeada al entero más cercano
y no la truncada.

Se usa para la distancia entre la bola blanca y la mira, que es lo que divide a
las dos componentes del tiro para dejarlas en un vector unidad. Medio píxel ahí
se nota en la dirección.

### El reproductor de sonido

Tres canales de nueve bytes desde 0xE010, cada uno con su contador, su puntero a
la partitura y el número de sonido que está tocando, que hace además de
prioridad: un sonido nuevo solo entra si su número es mayor o igual que el que
suena.

Lo que se pide no es un canal sino un **sonido**, y según su número se arrancan
uno, dos o tres canales a la vez con punteros consecutivos de la tabla de 0x5D1C.
Por debajo de 0x87 es un efecto de un canal; de 0x8A en adelante, música de tres.

Las notas llevan la duración en el nibble alto y el semitono en el bajo, y el
semitono 12 es un silencio. El divisor de frecuencia sale de la tabla de doce
que hay en 0x5D08 y se dobla tantas veces como octavas haya que bajar. El
volumen decae solo, por programa, comparando dos contadores.

Y un detalle de los que gustan: el registro de volumen del canal sale de rotar C
—que vale 1, 3 o 5— y sumarle 0x88. Da 8, 9 y 10, que son exactamente los tres
registros de volumen del PSG.

### Cosas que están ahí y no hacen nada

- 0x5962 escribe `(ix+002h)` **dos veces seguidas con el mismo valor**. Tres
  bytes que no cambian nada.
- En 0x4462 hay cuatro bytes (00 80 40 C0) que ninguna instrucción referencia, y
  la secuencia de su dirección no existe en toda la ROM. El código del menú salta
  por encima de ellos. Parecen una tabla abandonada.
- El puntero número 0 de la tabla de sonidos no existe: sus dos bytes son las
  duraciones 44 y 84 de la tabla de arriba, empalmada con esta. Nadie pide el
  sonido 0.

### Y dos que sí hacen, y son las mejores

`push hl` seguido de `pop hl` aparece varias veces en las rutinas que escriben
sprites y carteles (0x59E8, 0x5A01, 0x5B66). No mueven nada: son veintiún ciclos
de reloj de espera para que al VDP le dé tiempo entre dos escrituras
consecutivas.

Y en 0x5488 hay un `ld a,r`. El registro R es el contador de refresco de la
memoria dinámica, que va cambiando solo, así que sirve de número al azar sin
gastar nada. El cartucho se queda con su bit de abajo y con él le da la vuelta
al bit 0 de la pendiente recién calculada: cada dirección sale con una unidad de
ruido encima.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**45** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Magical Tree](https://antxiko.github.io/MagicalTree-disassembly/es/) | 9 | 116 | `refresca_el_marcador` (0x47F1) = `pinta_el_marcador` |
| [Cabbage Patch Kids](https://antxiko.github.io/CabbagePatchKids-disassembly/es/) | 8 | 97 | `pinta_el_numero_de_fase` (0x4833) = `PINTA_FASE` |
| [Circus Charlie](https://antxiko.github.io/CircusCharlie-disassembly/es/) | 7 | 67 | `pinta_lista_formato_a` (0x472E) = `pinta_rotulo` |
| [Athletic Land](https://antxiko.github.io/AthleticLand-disassembly/es/) | 6 | 111 | `paso_de_un_canal` (0x5C2B) = `SUENA_PASO` |
| [Hyper Sports 1](https://antxiko.github.io/HyperSports1-disassembly/es/) | 6 | 76 | `pinta_el_numero_de_fase` (0x4833) = `PREPARA_TABLERO_42E5` |
| [Monkey Academy](https://antxiko.github.io/MonkeyAcademy-disassembly/es/) | 6 | 105 | `paso_de_un_canal` (0x5C2B) = `SUENA_PASO` |
| [Konami’s Mahjong Dojo](https://antxiko.github.io/KonamisMahjongDojo-disassembly/es/) | 5 | 55 | `despachador` (0x40A0) = `despacha_por_tabla` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 5 | 43 | `programa_los_registros_del_vdp` (0x46AD) = `carga_los_registros` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
