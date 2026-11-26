# Lo que el cartucho dibuja

Debajo de cada pie está la dirección de donde sale. Todas son reconstruidas: se rehacen con <code>make imagenes</code> y no hace falta emulador.

![RECONSTRUIDA — la mesa entera, montada como la monta 0x4A39: el plano de 0x4C59 es una tira de (cuántas filas)(bloque comprimido) que se despliega desde la fila 7. Encima, las ocho entradas de 0x461F: la blanca, las seis de color en triángulo y, a la derecha del paño, la mira](../imagenes/mesa.png)

*RECONSTRUIDA — la mesa entera, montada como la monta 0x4A39: el plano de 0x4C59 es una tira de [cuántas filas][bloque comprimido] que se despliega desde la fila 7. Encima, las ocho entradas de 0x461F: la blanca, las seis de color en triángulo y, a la derecha del paño, la mira*

![RECONSTRUIDA — la misma mesa sin sprites. Se ven las seis troneras y, en las cuatro esquinas, los chaflanes de 45° que el código resuelve con la suma y la resta de las coordenadas](../imagenes/mesa_vacia.png)

*RECONSTRUIDA — la misma mesa sin sprites. Se ven las seis troneras y, en las cuatro esquinas, los chaflanes de 45° que el código resuelve con la suma y la resta de las coordenadas*

![RECONSTRUIDA de 0x4A70 — los 59 tiles de la mesa con su color. Los patrones se copian tal cual y los colores vienen comprimidos aparte, en 0x4C40, con el mismo formato que el resto de los dibujos](../imagenes/tiles.png)

*RECONSTRUIDA de 0x4A70 — los 59 tiles de la mesa con su color. Los patrones se copian tal cual y los colores vienen comprimidos aparte, en 0x4C40, con el mismo formato que el resto de los dibujos*

![RECONSTRUIDA de 0x4B30 — los dibujos de sprite de 16×16: la bola blanca, las seis numeradas y el punto de la mira. El noveno no es un dibujo: los 288 bytes que se copian se pasan del final y caen sobre los colores comprimidos de la mesa](../imagenes/sprites.png)

*RECONSTRUIDA de 0x4B30 — los dibujos de sprite de 16×16: la bola blanca, las seis numeradas y el punto de la mira. El noveno no es un dibujo: los 288 bytes que se copian se pasan del final y caen sobre los colores comprimidos de la mesa*

![RECONSTRUIDA de 0x5788 — el BILLIARDS verde del título. Son quince columnas de dos tiles, no quince letras: la animación de 0x48B8 suelta una columna por llamada](../imagenes/rotulo.png)

*RECONSTRUIDA de 0x5788 — el BILLIARDS verde del título. Son quince columnas de dos tiles, no quince letras: la animación de 0x48B8 suelta una columna por llamada*

![RECONSTRUIDA de 0x4136 — los 48 glifos que el cartucho lleva propios, cargados en los tiles 0x30 a 0x5F. Como esos números coinciden con el ASCII, las listas de texto escriben las palabras tal cual](../imagenes/fuente.png)

*RECONSTRUIDA de 0x4136 — los 48 glifos que el cartucho lleva propios, cargados en los tiles 0x30 a 0x5F. Como esos números coinciden con el ASCII, las listas de texto escriben las palabras tal cual*

![RECONSTRUIDA de 0x498D — los 26 tiles del logotipo KONAMI, descomprimidos y montados en las tres filas de 3, 11 y 12 tiles que reparte 0x491E al hacerlo subir por la pantalla del título](../imagenes/logo_konami.png)

*RECONSTRUIDA de 0x498D — los 26 tiles del logotipo KONAMI, descomprimidos y montados en las tres filas de 3, 11 y 12 tiles que reparte 0x491E al hacerlo subir por la pantalla del título*
