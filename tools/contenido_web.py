#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = "Konami's Billiards"
EDITOR = ''
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/KonamisBilliards-disassembly'

CODIGO = 5343
DATOS = 11041
DENSIDAD = '39,2 %'
ESTADOS = 16
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
RUTINAS = 333

PIE_LEGAL = {'es': "<em>Konami's Billiards</em> lo publico Konami para MSX; su numero de catalogo es RC-706 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.", 'en': "<em>Konami's Billiards</em> was published by Konami for the MSX; its catalogue number is RC-706 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work."}

PORTADA = {
    'es': dict(
        titulo="Konami's Billiards — desensamblado comentado",
        claim='Dieciséis kilobytes de los que el juego ocupa ocho: arranca, engancha la interrupción y se queda en un <code>jr $</code> para siempre. La partida entera cabe dentro del gancho de vídeo, repartida en dieciséis estados, y dentro hay una física de choques con trigonometría, raíces cuadradas y rebotes a cuarenta y cinco grados.',
        ficha=['Konami · <b>©KONAMI 1984</b>', 'Cartucho <b>RC-706</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>38741612…</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('16', 'estados del juego'), ('333', 'rutinas identificadas'), ('5.343', 'bytes de código'), ('11.041', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Todas las imágenes están <b>reconstruidas</b>: las dibuja una herramienta que repite, instrucción a instrucción, las rutinas de carga y los dos intérpretes de dibujo del cartucho sobre una memoria de vídeo vacía, y luego revela esa VRAM como la revelaría el VDP. Que la mesa salga bien es la prueba de que las rutinas se han entendido bien. El listado y las cifras salen del binario y se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo="Konami's Billiards — a commented disassembly",
        claim='Sixteen kilobytes of which the game uses eight: it boots, hooks the interrupt and settles into a <code>jr $</code> forever. The whole game fits inside the video hook, split across sixteen states, and inside it there is collision physics with trigonometry, square roots and forty-five degree bounces.',
        ficha=['Konami · <b>©KONAMI 1984</b>', 'Cartridge <b>RC-706</b>, 16 KB', 'MSX1 · <b>page 1</b>', 'Dump <b>38741612…</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('16', 'game states'), ('333', 'routines identified'), ('5,343', 'bytes of code'), ('11,041', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>There is not a single screenshot here.</b> Every picture is <b>reconstructed</b>: a tool replays the cartridge's loading routines and its two drawing interpreters, instruction by instruction, onto an empty video memory, and then develops that VRAM the way the VDP would. The table coming out right is the proof that the routines have been understood. The listing and the numbers come from the binary and are reproduced with <code>make</code>.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('mesa.png',
  'RECONSTRUIDA — la mesa entera, montada como la monta 0x4A39: el plano de 0x4C59 es una tira de '
  '[cuántas filas][bloque comprimido] que se despliega desde la fila 7. Encima, las ocho entradas '
  'de 0x461F: la blanca, las seis de color en triángulo y, a la derecha del paño, la mira',
  'RECONSTRUCTED — the whole table, laid out the way 0x4A39 lays it: the plan at 0x4C59 is a strip '
  'of [how many rows][compressed block] unrolled from row 7 down. On top, the eight entries from '
  '0x461F: the cue ball, the six coloured ones in a triangle and, to the right of the cloth, the '
  'aiming point'),
 ('mesa_vacia.png',
  'RECONSTRUIDA — la misma mesa sin sprites. Se ven las seis troneras y, en las cuatro esquinas, '
  'los chaflanes de 45° que el código resuelve con la suma y la resta de las coordenadas',
  'RECONSTRUCTED — the same table with no sprites. The six pockets are visible and, at the four '
  'corners, the 45° chamfers the code resolves using the sum and the difference of the '
  'coordinates'),
 ('tiles.png',
  'RECONSTRUIDA de 0x4A70 — los 59 tiles de la mesa con su color. Los patrones se copian tal cual '
  'y los colores vienen comprimidos aparte, en 0x4C40, con el mismo formato que el resto de los '
  'dibujos',
  'RECONSTRUCTED from 0x4A70 — the 59 table tiles with their colour. The patterns are copied '
  'verbatim and the colours come compressed separately, at 0x4C40, in the same format as the rest '
  'of the artwork'),
 ('sprites.png',
  'RECONSTRUIDA de 0x4B30 — los dibujos de sprite de 16×16: la bola blanca, las seis numeradas y '
  'el punto de la mira. El noveno no es un dibujo: los 288 bytes que se copian se pasan del final '
  'y caen sobre los colores comprimidos de la mesa',
  'RECONSTRUCTED from 0x4B30 — the 16×16 sprite drawings: the cue ball, the six numbered ones and '
  'the aiming dot. The ninth is not a drawing: the 288 bytes copied overrun the end and land on '
  "the table's compressed colours"),
 ('rotulo.png',
  'RECONSTRUIDA de 0x5788 — el BILLIARDS verde del título. Son quince columnas de dos tiles, no '
  'quince letras: la animación de 0x48B8 suelta una columna por llamada',
  'RECONSTRUCTED from 0x5788 — the green BILLIARDS from the title screen. That is fifteen two-tile '
  'columns, not fifteen letters: the animation at 0x48B8 releases one column per call'),
 ('fuente.png',
  'RECONSTRUIDA de 0x4136 — los 48 glifos que el cartucho lleva propios, cargados en los tiles '
  '0x30 a 0x5F. Como esos números coinciden con el ASCII, las listas de texto escriben las '
  'palabras tal cual',
  'RECONSTRUCTED from 0x4136 — the 48 glyphs the cartridge carries itself, loaded into tiles 0x30 '
  'to 0x5F. Since those numbers match ASCII, the text lists spell the words out literally'),
 ('logo_konami.png',
  'RECONSTRUIDA de 0x498D — los 26 tiles del logotipo KONAMI, descomprimidos y montados en las '
  'tres filas de 3, 11 y 12 tiles que reparte 0x491E al hacerlo subir por la pantalla del título',
  'RECONSTRUCTED from 0x498D — the 26 tiles of the KONAMI logo, decompressed and laid out in the '
  'rows of 3, 11 and 12 tiles that 0x491E uses as it scrolls them up the title screen')]
