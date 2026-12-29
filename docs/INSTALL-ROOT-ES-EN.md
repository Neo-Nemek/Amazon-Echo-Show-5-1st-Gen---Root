# Beginner's guide / Guía para principiantes

[English](#english) · [Español](#español)

<a id="english"></a>

## English — Complete preparation and ROOT installation

For a Windows PC and an Amazon Echo Show 5 **1st generation, model H23K37 (CHECKERS)** running **Fire OS 7.1.2 build NS65751**. This procedure is specific to the bootloader build recorded on the tested device: `44072a3-20240709_170103`.

> **Important:** Unlocking the bootloader modifies low-level device software. Using the wrong package or interrupting the process can permanently damage the Echo. Keep the original power supply connected and do not disconnect power or USB while Amonet is running. Do not use packages for other Echo models.

### 1. Unlock the bootloader and install TWRP

The tested Echo was unlocked with **Amonet Checkers v2.0.2**, using its Windows script `fastbrick.bat`. This same package also installs **TWRP 3.7.0_9-0**; a separate TWRP installation was not needed.

1. Download the package **`amonet-checkers-v2.0.2.zip`** from the [R0rt1z2 XDA thread for Echo Show 5 1st Gen (CHECKERS)](https://xdaforums.com/t/unlock-root-twrp-unbrick-amazon-echo-show-5-1st-gen-2019-checkers.4762900/).
2. Extract the ZIP on the Windows PC. Use only the CHECKERS package, not a package for another Echo.
3. Connect the Echo to its power supply. To enter FASTBOOT, disconnect its power, then hold **Volume Down + Volume Up + Microphone Off** together while reconnecting power. Keep holding until the FASTBOOT screen appears. Connect the Echo to the PC with a USB data cable.
4. Open Command Prompt in the extracted Amonet folder and run:

```bat
fastbrick.bat
```

5. The script checks the device and bootloader and selects the matching payload. For the tested bootloader `44072a3-20240709_170103`, it selected `bin\\fastbrick-20240709.img`. When asked, type `YES` only after confirming the device is the first-generation CHECKERS.
6. **Do not disconnect the power or USB cable.** Amonet rewrites the bootloader and may take several minutes. Wait until the Echo restarts into TWRP. Do not interrupt it, even if the USB connection temporarily disappears.

When Amonet finishes, the Echo should have an unlocked bootloader and **TWRP 3.7.0_9-0** installed. To enter TWRP again later, disconnect power, hold **Volume Up**, and reconnect power.

If the detected model or bootloader build differs from the target above, or the script reports an error, stop. Do not force the operation or try a payload from another device.

### 2. Prepare ADB on Windows

1. Download **SDK Platform-Tools for Windows** from [Google's official page](https://developer.android.com/tools/releases/platform-tools).
2. Extract the ZIP contents into `C:\\ADB`. The file `adb.exe` must be directly inside that folder.
3. Connect the Echo to the PC with a USB data cable and start TWRP.
4. Open Command Prompt and run:

```bat
C:\ADB\adb.exe devices
```

A device should appear in the list. If the list is empty or says `unauthorized`, stop and fix the USB/ADB connection first.

### 3. Download the correct ROOT image

1. Open the [ROOT image in this repository](../Amazon-Echo-Show-5-ROOT-8892.img).
2. On GitHub, click **Download raw file** (or the download icon).
3. Save it in the Windows **Downloads** folder. Its exact filename must be:
   `Amazon-Echo-Show-5-ROOT-8892.img`

Do not use `boot_8892.img` or any other similarly named file.

### 4. Verify the ROOT image

The file must have this exact size and SHA-256:

- Size: **16,777,216 bytes**
- SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`

In Windows:

1. Click Start, type `cmd`, and open Command Prompt.
2. Copy and run:

```bat
certutil -hashfile "%USERPROFILE%\\Downloads\\Amazon-Echo-Show-5-ROOT-8892.img" SHA256
```

3. Compare the result with the SHA-256 above. They must match exactly.
4. Right-click the file in Downloads, choose **Properties**, and confirm the size is 16,777,216 bytes.

If either value differs, stop. Do not flash the file.

### 5. Copy the image to the Echo

With the Echo running TWRP, run:

```bat
C:\ADB\adb.exe push "%USERPROFILE%\\Downloads\\Amazon-Echo-Show-5-ROOT-8892.img" /sdcard/
```

Wait until ADB reports that the transfer has completed.

### 6. Install the ROOT image from TWRP

1. On the Echo, tap **Install**.
2. Tap **Install Image** (not Install ZIP).
3. Browse to internal storage and select `Amazon-Echo-Show-5-ROOT-8892.img`.
4. Select **Boot** as the target partition only.
5. Check the selection carefully. Do not select Recovery, System, Vendor, or any other partition.
6. Confirm the operation and wait for TWRP to report success.
7. Choose **Reboot → System**.

If TWRP does not show **Install Image** or the **Boot** partition, stop. Do not guess or select another partition.

### 7. What success looks like

Fire OS should start normally. When USB debugging/ADB is available, the ADB shell provided by this image should report root (UID 0). This is **ADB shell root**; it is not Magisk and does not give root access to ordinary Android apps.

---

<a id="español"></a>

## Español — Preparación completa e instalación de ROOT

Esta guía está pensada para un PC con Windows y un Amazon Echo Show 5 **de primera generación, modelo H23K37 (CHECKERS)** con **Fire OS 7.1.2, compilación NS65751**. El procedimiento corresponde al bootloader registrado en el dispositivo probado: `44072a3-20240709_170103`.

> **Importante:** Desbloquear el bootloader modifica componentes de bajo nivel. Utilizar el paquete equivocado o interrumpir el proceso puede dañar permanentemente el Echo. Mantén conectada la fuente de alimentación original y no desconectes la alimentación ni el USB mientras Amonet esté trabajando. No utilices paquetes de otros modelos Echo.

### 1. Desbloquear el bootloader e instalar TWRP

El Echo probado se desbloqueó con **Amonet Checkers v2.0.2**, utilizando su script para Windows `fastbrick.bat`. Este mismo paquete instala también **TWRP 3.7.0_9-0**; no fue necesario instalar TWRP por separado.

1. Descarga el paquete **`amonet-checkers-v2.0.2.zip`** desde el [hilo de R0rt1z2 en XDA para Echo Show 5 de primera generación (CHECKERS)](https://xdaforums.com/t/unlock-root-twrp-unbrick-amazon-echo-show-5-1st-gen-2019-checkers.4762900/).
2. Descomprime el ZIP en el PC. Utiliza exclusivamente el paquete CHECKERS, no uno destinado a otro Echo.
3. Conecta el Echo a su fuente de alimentación. Para entrar en FASTBOOT, desconecta la alimentación y, mientras vuelves a conectarla, mantén pulsados a la vez **Volumen abajo + Volumen arriba + Micrófono desactivado**. No sueltes hasta que aparezca la pantalla FASTBOOT. Conecta el Echo al PC con un cable USB que permita transferir datos.
4. Abre el Símbolo del sistema dentro de la carpeta de Amonet descomprimida y ejecuta:

```bat
fastbrick.bat
```

5. El script comprueba el dispositivo y la versión del bootloader y selecciona el archivo adecuado. En el bootloader del dispositivo probado, `44072a3-20240709_170103`, seleccionó `bin\\fastbrick-20240709.img`. Cuando lo solicite, escribe `YES` únicamente después de confirmar que se trata del CHECKERS de primera generación.
6. **No desconectes la alimentación ni el cable USB.** Amonet modifica el bootloader y puede tardar varios minutos. Espera hasta que el Echo se reinicie y entre en TWRP. No interrumpas el proceso aunque la conexión USB desaparezca temporalmente.

Al terminar Amonet, el Echo debe tener el bootloader desbloqueado y **TWRP 3.7.0_9-0** instalado. Para volver a entrar en TWRP más adelante, desconecta la alimentación, mantén pulsado **Volumen arriba** y vuelve a conectar la alimentación.

Si el modelo o la versión del bootloader detectados no coinciden con los indicados, o el script muestra un error, detente. No fuerces la operación ni pruebes una imagen destinada a otro dispositivo.

### 2. Preparar ADB en Windows

1. Descarga **SDK Platform-Tools para Windows** desde la [página oficial de Google](https://developer.android.com/tools/releases/platform-tools).
2. Descomprime el ZIP en `C:\\ADB`. El archivo `adb.exe` debe quedar directamente dentro de esa carpeta.
3. Conecta el Echo al PC con un cable USB de datos e inicia TWRP.
4. Abre el Símbolo del sistema y ejecuta:

```bat
C:\ADB\adb.exe devices
```

Debe aparecer un dispositivo en la lista. Si está vacía o aparece `unauthorized`, detente y soluciona primero la conexión USB/ADB.

### 3. Descargar la imagen ROOT correcta

1. Abre la [imagen ROOT de este repositorio](../Amazon-Echo-Show-5-ROOT-8892.img).
2. En GitHub, pulsa **Download raw file** (o el icono de descarga).
3. Guárdala en la carpeta **Descargas** de Windows. El nombre debe ser exactamente:
   `Amazon-Echo-Show-5-ROOT-8892.img`

No utilices `boot_8892.img` ni ningún otro archivo con un nombre parecido.

### 4. Comprobar la imagen ROOT

El archivo debe tener exactamente este tamaño y SHA-256:

- Tamaño: **16.777.216 bytes**
- SHA-256: `59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b`

En Windows:

1. Pulsa Inicio, escribe `cmd` y abre el Símbolo del sistema.
2. Copia y ejecuta:

```bat
certutil -hashfile "%USERPROFILE%\\Downloads\\Amazon-Echo-Show-5-ROOT-8892.img" SHA256
```

3. Compara el resultado con el SHA-256 anterior. Deben coincidir exactamente.
4. Haz clic derecho sobre el archivo en Descargas, elige **Propiedades** y comprueba que su tamaño sea 16.777.216 bytes.

Si alguno de los dos valores no coincide, detente. No grabes el archivo.

### 5. Copiar la imagen al Echo

Con el Echo iniciado en TWRP, ejecuta:

```bat
C:\ADB\adb.exe push "%USERPROFILE%\\Downloads\\Amazon-Echo-Show-5-ROOT-8892.img" /sdcard/
```

Espera a que ADB indique que la transferencia ha terminado.

### 6. Instalar la imagen ROOT desde TWRP

1. En el Echo, pulsa **Install**.
2. Pulsa **Install Image** (no Install ZIP).
3. Entra en el almacenamiento interno y selecciona `Amazon-Echo-Show-5-ROOT-8892.img`.
4. Selecciona únicamente **Boot** como partición de destino.
5. Comprueba bien la selección. No elijas Recovery, System, Vendor ni ninguna otra partición.
6. Confirma la operación y espera a que TWRP indique que ha terminado correctamente.
7. Selecciona **Reboot → System**.

Si TWRP no muestra **Install Image** o no aparece la partición **Boot**, detente. No adivines ni selecciones otra partición.

### 7. Cómo saber si ha funcionado

Fire OS debe arrancar con normalidad. Cuando la depuración USB/ADB esté disponible, la shell ADB proporcionada por esta imagen debe tener permisos root (UID 0). Es **root para la shell ADB**: no es Magisk y no concede permisos root a las aplicaciones Android normales.
