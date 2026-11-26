# What the cartridge draws

Under each caption is the address it comes from. They are all reconstructed: <code>make imagenes</code> rebuilds them and no emulator is needed.

![RECONSTRUCTED — the whole table, laid out the way 0x4A39 lays it: the plan at 0x4C59 is a strip of (how many rows)(compressed block) unrolled from row 7 down. On top, the eight entries from 0x461F: the cue ball, the six coloured ones in a triangle and, to the right of the cloth, the aiming point](imagenes/mesa.png)

*RECONSTRUCTED — the whole table, laid out the way 0x4A39 lays it: the plan at 0x4C59 is a strip of [how many rows][compressed block] unrolled from row 7 down. On top, the eight entries from 0x461F: the cue ball, the six coloured ones in a triangle and, to the right of the cloth, the aiming point*

![RECONSTRUCTED — the same table with no sprites. The six pockets are visible and, at the four corners, the 45° chamfers the code resolves using the sum and the difference of the coordinates](imagenes/mesa_vacia.png)

*RECONSTRUCTED — the same table with no sprites. The six pockets are visible and, at the four corners, the 45° chamfers the code resolves using the sum and the difference of the coordinates*

![RECONSTRUCTED from 0x4A70 — the 59 table tiles with their colour. The patterns are copied verbatim and the colours come compressed separately, at 0x4C40, in the same format as the rest of the artwork](imagenes/tiles.png)

*RECONSTRUCTED from 0x4A70 — the 59 table tiles with their colour. The patterns are copied verbatim and the colours come compressed separately, at 0x4C40, in the same format as the rest of the artwork*

![RECONSTRUCTED from 0x4B30 — the 16×16 sprite drawings: the cue ball, the six numbered ones and the aiming dot. The ninth is not a drawing: the 288 bytes copied overrun the end and land on the table's compressed colours](imagenes/sprites.png)

*RECONSTRUCTED from 0x4B30 — the 16×16 sprite drawings: the cue ball, the six numbered ones and the aiming dot. The ninth is not a drawing: the 288 bytes copied overrun the end and land on the table's compressed colours*

![RECONSTRUCTED from 0x5788 — the green BILLIARDS from the title screen. That is fifteen two-tile columns, not fifteen letters: the animation at 0x48B8 releases one column per call](imagenes/rotulo.png)

*RECONSTRUCTED from 0x5788 — the green BILLIARDS from the title screen. That is fifteen two-tile columns, not fifteen letters: the animation at 0x48B8 releases one column per call*

![RECONSTRUCTED from 0x4136 — the 48 glyphs the cartridge carries itself, loaded into tiles 0x30 to 0x5F. Since those numbers match ASCII, the text lists spell the words out literally](imagenes/fuente.png)

*RECONSTRUCTED from 0x4136 — the 48 glyphs the cartridge carries itself, loaded into tiles 0x30 to 0x5F. Since those numbers match ASCII, the text lists spell the words out literally*

![RECONSTRUCTED from 0x498D — the 26 tiles of the KONAMI logo, decompressed and laid out in the rows of 3, 11 and 12 tiles that 0x491E uses as it scrolls them up the title screen](imagenes/logo_konami.png)

*RECONSTRUCTED from 0x498D — the 26 tiles of the KONAMI logo, decompressed and laid out in the rows of 3, 11 and 12 tiles that 0x491E uses as it scrolls them up the title screen*
