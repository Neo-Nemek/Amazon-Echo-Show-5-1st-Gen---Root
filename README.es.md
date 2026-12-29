# Amazon Echo Show 5 (1.ª generación) — CHECKERS ADB Root

Documentación independiente del acceso root mediante ADB USB para el Echo Show 5 de primera generación, modelo H23K37 y codename CHECKERS.

**Objetivo probado:** Fire OS 7.1.2, compilación NS65751.

## Resultado

La imagen instalada proporciona root a la shell ADB USB: UID 0 y contexto SELinux `u:r:su:s0`. No es Magisk ni MagiskSU y no concede root a aplicaciones Android arbitrarias. No habilita un listener ADB TCP en el puerto 5555.

El kernel original se conserva byte por byte. Las modificaciones están en el ramdisk y en los metadatos de la imagen boot.

## Identidad de la imagen verificada

- Archivo: `boot_adbroot_8892_headerfix.img`
- Tamaño: 16.777.216 bytes
- SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`

El binario exacto **todavía no está publicado**. Un archivo independiente llamado `boot_8892.img` tiene un hash diferente y queda expresamente excluido. No flashees una imagen basándote únicamente en un nombre parecido.

## Detalles técnicos

- Android BOOT v0, page size 2048 bytes.
- Direcciones stock: kernel `0x40008000`, ramdisk `0x44000000`, second `0x40f00000`, tags `0x48000000`.
- `sbin/adbd` del ramdisk: Google Android 7.1.1 userdebug ARM32.
- Propiedades: `ro.secure=0`, `ro.adb.secure=0`, `ro.debuggable=1`, `persist.sys.usb.config=mtp,adb`.
- Servicio Amazon `/sbin/adbd --root_seclabel=u:r:su:s0` conservado.
- Listener ADB TCP eliminado; `init.fosflags.sh` original preservado.
- Política SELinux ajustada para el objetivo 8892 exacto.

La partición p9 instalada (`/dev/block/mmcblk0p9`) se leyó de nuevo y se verificó byte por byte. Fire OS arrancó correctamente y ADB USB devolvió UID 0.

## Seguridad y compatibilidad

Esta documentación se limita al H23K37 / CHECKERS con Fire OS 7.1.2 compilación NS65751. No se afirma compatibilidad con otros modelos Echo, revisiones de hardware ni compilaciones. Modificar el arranque puede dejar el dispositivo sin iniciar. Conserva una copia completa de las particiones originales y verifica los hashes antes de escribir.

Queda pendiente publicar el procedimiento de construcción reproducible, el binario verificado exacto y una guía de restauración contrastada con los archivos originales.

## Separación del proyecto

Este repositorio es exclusivamente para CHECKERS ADB root. TWRP CHECKERS es un proyecto separado. TECHO5 Smart Life y otras modificaciones Echo quedan fuera de alcance.

No se ha asignado licencia; por defecto, todos los derechos quedan reservados.
