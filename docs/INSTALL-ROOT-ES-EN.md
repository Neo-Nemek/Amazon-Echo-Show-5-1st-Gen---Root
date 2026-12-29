# Beginner's guide / Guía para principiantes

[English](#english) · [Español](#español)

<a id="english"></a>

## English — Install the ROOT image

This guide is for a Windows PC and an Amazon Echo Show 5 **1st generation, model H23K37 (CHECKERS)** running **Fire OS 7.1.2 build NS65751**. It assumes that TWRP is already installed and working on the Echo. It does not explain how to install TWRP.

> **Important:** Do not use this image on another Echo model or software build. Flashing the wrong image or selecting the wrong partition can make the device unbootable.

### 1. Download the correct file

1. Open the [ROOT image in this repository](../Amazon-Echo-Show-5-ROOT-8892.img).
2. On GitHub, click **Download raw file** (or the download icon).
3. Save the file in your Windows **Downloads** folder.
4. The filename must be exactly:
   `Amazon-Echo-Show-5-ROOT-8892.img`

Do not use `boot_8892.img` or any other similarly named file.

### 2. Check that the download is correct

The file must have this exact size and SHA-256:

- Size: **16,777,216 bytes**
- SHA-256: **59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b**

To check it in Windows:

1. Click the Windows **Start** button.
2. Type `cmd` and open **Command Prompt**.
3. Copy this line, paste it into the black window, and press Enter:

```bat
certutil -hashfile "%USERPROFILE%\Downloads\Amazon-Echo-Show-5-ROOT-8892.img" SHA256
```

4. Compare the long code shown with the SHA-256 above. They must match exactly.
5. To check the size, open Downloads, right-click the file, choose **Properties**, and check **Size**. It must be 16,777,216 bytes.

If the hash or size is different, **stop**. Do not flash the file.

### 3. Prepare ADB and copy the image to the Echo

This method uses Google's Android Platform-Tools (ADB) from Windows while the Echo is booted into TWRP.

1. If ADB is not already installed, download **SDK Platform-Tools for Windows** from [Google's official page](https://developer.android.com/tools/releases/platform-tools).
2. Extract the ZIP contents into a folder named `C:\\ADB`. The file `adb.exe` must be directly inside that folder.
3. Connect the Echo to the PC with a USB data cable.
2. Start TWRP on the Echo.
3. On the PC, open Command Prompt (Start → type `cmd`).
4. Type the following command and press Enter:

```bat
C:\ADB\adb.exe devices
```

5. Check that a device is listed. If the list is empty or says `unauthorized`, stop and fix the USB/ADB connection first.
6. Copy the image to the Echo by typing this command and pressing Enter:

```bat
C:\ADB\adb.exe push "%USERPROFILE%\Downloads\Amazon-Echo-Show-5-ROOT-8892.img" /sdcard/
```

Wait until ADB reports that the file transfer has completed.

### 4. Flash the image in TWRP

1. On the Echo's TWRP screen, tap **Install**.
2. Tap **Install Image** (not Install ZIP).
3. Browse to the internal storage folder and select `Amazon-Echo-Show-5-ROOT-8892.img`.
4. When TWRP asks which partition to write, select **Boot** only.
5. Check the selection carefully. Do not select Recovery, System, Vendor, or any other partition.
6. Swipe to confirm the flash and wait for TWRP to report success.
7. Return to the main TWRP screen and choose **Reboot → System**.

If your TWRP does not show **Install Image**, does not show a **Boot** partition, or displays different options, stop. Do not guess or select another partition.

### 5. What success looks like

Fire OS should start normally. When USB debugging/ADB is available, the ADB shell provided by this image should report root (UID 0). This is **ADB shell root**; it is not Magisk and does not give root access to ordinary Android apps.

### Important notes

- The image is the verified release for H23K37 / CHECKERS, Fire OS 7.1.2 build NS65751.
- The image is 16 MiB and its SHA-256 must match the value in step 2.
- Keep your original full partition backup somewhere safe before changing the boot partition.
- If any screen or option differs from this guide, stop and ask before continuing.

---

<a id="español"></a>

## Español — Instalar la imagen ROOT

Esta guía está pensada para un PC con Windows y un Amazon Echo Show 5 **de primera generación, modelo H23K37 (CHECKERS)** con **Fire OS 7.1.2, compilación NS65751**. Da por hecho que TWRP ya está instalado y funciona en el Echo. No explica cómo instalar TWRP.

> **Importante:** No utilices esta imagen en otro modelo Echo ni en otra versión del sistema. Grabar una imagen incorrecta o elegir una partición equivocada puede impedir que el dispositivo arranque.

### 1. Descargar el archivo correcto

1. Abre la [imagen ROOT de este repositorio](../Amazon-Echo-Show-5-ROOT-8892.img).
2. En GitHub, pulsa **Download raw file** (o el icono de descarga).
3. Guarda el archivo en la carpeta **Descargas** de Windows.
4. El nombre debe ser exactamente:
   `Amazon-Echo-Show-5-ROOT-8892.img`

No utilices `boot_8892.img` ni ningún otro archivo con un nombre parecido.

### 2. Comprobar que la descarga es correcta

El archivo debe tener exactamente este tamaño y SHA-256:

- Tamaño: **16.777.216 bytes**
- SHA-256: **59a1987891e25c9ada2371af9e6cc7629effe0a98b6f6076f942e32ecfac2d2b**

Para comprobarlo en Windows:

1. Pulsa el botón **Inicio** de Windows.
2. Escribe `cmd` y abre **Símbolo del sistema**.
3. Copia esta línea, pégala en la ventana negra y pulsa Intro:

```bat
certutil -hashfile "%USERPROFILE%\Downloads\Amazon-Echo-Show-5-ROOT-8892.img" SHA256
```

4. Compara el código largo que aparece con el SHA-256 indicado arriba. Deben coincidir exactamente.
5. Para comprobar el tamaño, abre Descargas, haz clic derecho sobre el archivo y elige **Propiedades**. Debe indicar 16.777.216 bytes.

Si el hash o el tamaño no coinciden, **detente**. No grabes el archivo.

### 3. Preparar ADB y copiar la imagen al Echo

Este método utiliza Android Platform-Tools (ADB) de Google desde Windows mientras el Echo está iniciado en TWRP.

1. Si todavía no tienes ADB instalado, descarga **SDK Platform-Tools para Windows** desde la [página oficial de Google](https://developer.android.com/tools/releases/platform-tools).
2. Descomprime el ZIP en una carpeta llamada `C:\\ADB`. El archivo `adb.exe` debe quedar directamente dentro de esa carpeta.
3. Conecta el Echo al PC con un cable USB que permita transferir datos.
2. Inicia TWRP en el Echo.
3. En el PC, abre el Símbolo del sistema (Inicio → escribe `cmd`).
4. Escribe este comando y pulsa Intro:

```bat
C:\ADB\adb.exe devices
```

5. Comprueba que aparece un dispositivo en la lista. Si la lista está vacía o aparece `unauthorized`, detente y soluciona primero la conexión USB/ADB.
6. Copia la imagen al Echo escribiendo este comando y pulsando Intro:

```bat
C:\ADB\adb.exe push "%USERPROFILE%\Downloads\Amazon-Echo-Show-5-ROOT-8892.img" /sdcard/
```

Espera a que ADB indique que la transferencia ha terminado.

### 4. Grabar la imagen desde TWRP

1. En la pantalla de TWRP del Echo, pulsa **Install**.
2. Pulsa **Install Image** (no Install ZIP).
3. Entra en el almacenamiento interno y selecciona `Amazon-Echo-Show-5-ROOT-8892.img`.
4. Cuando TWRP pregunte en qué partición debe escribirla, selecciona únicamente **Boot**.
5. Comprueba bien la selección. No elijas Recovery, System, Vendor ni ninguna otra partición.
6. Desliza para confirmar la grabación y espera a que TWRP indique que ha terminado correctamente.
7. Vuelve a la pantalla principal de TWRP y selecciona **Reboot → System**.

Si tu TWRP no muestra **Install Image**, no aparece la partición **Boot** o ves opciones diferentes, detente. No adivines ni selecciones otra partición.

### 5. Cómo saber si ha funcionado

Fire OS debe arrancar con normalidad. Cuando la depuración USB/ADB esté disponible, la shell ADB proporcionada por esta imagen debe tener permisos root (UID 0). Es **root para la shell ADB**: no es Magisk y no concede permisos root a las aplicaciones Android normales.

### Avisos importantes

- Esta imagen está verificada para H23K37 / CHECKERS con Fire OS 7.1.2, compilación NS65751.
- La imagen ocupa 16 MiB y su SHA-256 debe coincidir con el valor del paso 2.
- Conserva una copia completa de las particiones originales antes de modificar la partición Boot.
- Si alguna pantalla u opción no coincide con esta guía, detente y pregunta antes de continuar.
