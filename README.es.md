# Amazon Echo Show 5 (1.ª generación) — ROOT ADB

Acceso root mediante ADB USB para el Amazon Echo Show 5 de primera generación, modelo H23K37 y codename CHECKERS.

**Objetivo verificado:** Fire OS 7.1.2, compilación NS65751.

**[Guía de instalación para principiantes / Beginner installation guide](docs/INSTALL-ROOT-ES-EN.md)**

## Antes de instalar ROOT

Antes de grabar la imagen ROOT, el bootloader debe estar desbloqueado y **TWRP 3.7.0_9-0 debe estar instalado**. El dispositivo probado se preparó con **Amonet Checkers v2.0.2**: su procedimiento para Windows `fastbrick.bat` desbloquea el bootloader e instala TWRP en el mismo proceso. El paquete es específico del Echo Show 5 de primera generación (CHECKERS). Consulta la [guía completa para principiantes](docs/INSTALL-ROOT-ES-EN.md) y el [hilo de Amonet CHECKERS en XDA](https://xdaforums.com/t/unlock-root-twrp-unbrick-amazon-echo-show-5-1st-gen-2019-checkers.4762900/).

## Descarga

La imagen boot verificada está publicada en este repositorio con este nombre:

**[Amazon-Echo-Show-5-ROOT-8892.img](Amazon-Echo-Show-5-ROOT-8892.img)**

- Tamaño: 16.777.216 bytes
- SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`

Comprueba siempre el tamaño y el SHA-256 antes de utilizarla. No uses imágenes de otras fuentes por el mero hecho de tener un nombre parecido.

## Resultado

La imagen instalada proporciona root a la shell ADB USB: UID 0 y contexto SELinux `u:r:su:s0`. No es Magisk ni MagiskSU y no concede root a aplicaciones Android arbitrarias. No habilita un listener ADB TCP en el puerto 5555.

El kernel original se conserva byte por byte. Las modificaciones están en el ramdisk y en los metadatos de la imagen boot.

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

Este proyecto se limita al H23K37 / CHECKERS con Fire OS 7.1.2 compilación NS65751. No se afirma compatibilidad con otros modelos Echo, revisiones de hardware ni compilaciones. Modificar el arranque puede dejar el dispositivo sin iniciar. Conserva una copia completa de las particiones originales y verifica el hash del archivo antes de escribir.
