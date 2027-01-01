<h1 style="color: #abd7e5" align="center">Installing OpenPLC Bootloader</h1>

> [!WARNING]
> This is irreversible. The stock firmware is read-protected, so it cannot be backed up, and step 6 erases it.

<p align="center">
  <img src="images/plc-board.webp" alt="FX3U-24MT board with the BOOT0 pads circled in red and the RUN/STOP switch circled in green" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
  <br>
  <em>Red: bridging these two pads pulls BOOT0 HIGH, which starts the chip in bootloader mode. Green: the RUN/STOP switch (where STOP is labelled POWER on the board).</em>
</p>

<h2>Equipment Needed</h2>

- 1x Jumper Lead
- 1x FX3U-24MT
- 1x 24V Power Supply
- 1x USB to RS-232 (DB9) cable
- 1x ARM64 Linux machine (e.g., Raspberry Pi)

<h2>How OpenPLC Bootloader Works</h2>

Without the OpenPLC Bootloader, uploads go through the chip's built-in ROM Bootloader. It only runs when BOOT0 is HIGH at power-on, so the pads must be bridged for every upload.

The OpenPLC Bootloader is installed at the start of MAIN FLASH, so it runs first on every normal power-on. It then checks the switch position:

- **RUN:** Waits for a new program over serial (RUN LED off)
- **STOP:** Starts the installed program and enables Modbus (RUN LED blinks)

> [!NOTE]
> The switch labels on this board are the reverse of what the firmware expects, so the positions above are the opposite of what the names suggest. Go by the RUN LED if unsure.

BOOT0 is only needed once, to install the OpenPLC Bootloader itself.

<br>

<p align="center">
  <img src="images/fx3u-overview.png" alt="FX3U memory layout showing the ROM bootloader, and main flash holding the OpenPLC bootloader and the installed program" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
  <br>
  <em>FX3U memory layout: ROM bootloader and main flash</em>
</p>

<h2>Instructions</h2>

### 1. Setting up

```bash
sudo apt update
sudo apt install -y stm32flash git python3-venv python3-pip build-essential flex bison autoconf automake
```

### 2. Install kinsamanka/openplc-uploader

```bash
cd ~
git clone --recurse-submodules https://github.com/kinsamanka/openplc-uploader.git
cd openplc-uploader
python3 -m venv venv
venv/bin/pip install platformio
```

### 3. Make ARM64 compatible

```bash
sed -i 's|^\[env\]$|&\nplatform_packages =\n platformio/toolchain-gccarmnoneeabi@1.140201.0\n platformio/framework-arduinoststm32@4.30000.0|' platformio.ini
sed -i 's|^\[fx_common\]$|&\nboard_build.flash_offset = 0x1000|' platformio.ini
sed -i '/-D VECT_TAB_OFFSET=0x1000/d' platformio.ini
```

### 4. Build an ARM64 iec2c

The bundled `iec2c` is not built for ARM64, so build one and swap it in.

```bash
cd ~
git clone --depth=1 -b platformio https://github.com/kinsamanka/matiec.git
cd matiec
autoreconf -i
./configure
make
cp iec2c ~/openplc-uploader/lib/matiec/bin/iec2c
```

### 5. Build the bootloader

```bash
cd ~/openplc-uploader
venv/bin/pio run -e stm32_bootloader
```

### 6. Flash

The OpenPLC Bootloader is installed through the ROM Bootloader, which needs BOOT0 HIGH at power-on.

**Enter bootloader mode**

1. Disconnect the 24V power supply.
2. Connect the RS-232 cable to the DB9 port.
3. Hold the jumper lead across the two pads circled in red (see image at the top).
4. Reconnect 24V power while keeping the pads bridged.
5. Release the jumper lead. The chip stays in the ROM Bootloader until it is powered off.

**Flash**

Replace `<port>` with your serial device, e.g. `/dev/ttyUSB0`.

```bash
# Confirm the chip responds (expect device ID 0x0414)
stm32flash <port>

# Remove read protection: this wipes the stock firmware
stm32flash -k <port>

# Write the bootloader and verify
stm32flash -w ~/openplc-uploader/.pio/build/stm32_bootloader/firmware.bin -v <port>
```

**Finish**

1. Disconnect power.
2. Move the switch (circled in green in the photo) to RUN, so the board waits for a program upload.
3. Reconnect power. The board now boots the OpenPLC Bootloader.
