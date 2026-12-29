<h1 style="color: #abd7e5" align="center">pharos</h1>

<p align="center">PHAROS is a teaching aid for the FX3U-24MT PLC. Students and staff can see the PLC's live state in a web browser or via an API, and staff can upload Structured Text programs through a staff-only dashboard.</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-in%20development-yellow" alt="status"/>
  <img src="https://img.shields.io/badge/Raspberry%20Pi-Zero%202%20W-A22846?style=flat&logo=raspberrypi&logoColor=white" alt="Raspberry Pi"/>
  <img src="https://img.shields.io/badge/PLC-FX3U--24MT-orange" alt="PLC"/>
</p>

<p align="center">
  <img src="docs/images/pharos-icon.png" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

<h2> Hardware Overview </h2>

PHAROS is built around a Raspberry Pi Zero 2 W, paired with a Display HAT Mini (PIM589) and a WS-19635 PoE Ethernet/USB HUB HAT. The enclosure is 3D-printed in PETG to withstand occasional high temperatures from the device.

<p align="center">
  <img src="docs/images/pharos-unit.png" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

<h2> Requirements </h2>

### Hardware

See the [Hardware Assembly guide](docs/hardware-assembly.md) to build your own unit.

- Raspberry Pi Zero 2 W
- Display HAT Mini (PIM589)
- WS-19635 PoE Ethernet/USB HUB HAT
- FX3U-24MT (OpenPLC Bootloader)
- USB to RS-232 (DB9) adapter
- microSD Card
- PAU0A AC600 Dual Band (2.4GHz and 5GHz) Wireless AC USB Adapter

### Software

- Raspberry Pi OS Lite (64-bit)
- Docker Engine (steps here https://docs.docker.com/engine/install/debian/)
- SSH access to the Raspberry Pi (user `pi`, hostname `pharos`)
- Git (on your computer)

<h2> Installation Steps </h2>

### 0. Flash the SD card

Flash Raspberry Pi OS Lite (64-bit) using the Raspberry Pi Imager application; ensure the flash has the following settings:

- Hostname: `pharos`
- Username: `pi`
- Enable SSH

Do not configure Wi-Fi when flashing; PHAROS manages the wireless interfaces, and configuring Wi-Fi may conflict with it. Utilise Ethernet for the steps below (ensure the Ethernet connection provides internet access).

### 1. Clone the repository

```bash
git clone https://github.com/lahlan-h/pharos.git
cd pharos
```

### 2. Find the serial adapter

List the adapters plugged into the Raspberry Pi

```bash
ssh pi@pharos.local ls /dev/serial/by-id/
```

### 3. Enable SPI on the Pi

```bash
# Enable SPI
ssh -t pi@pharos.local "sudo raspi-config nonint do_spi 0"

# Free GPIO 9 from SPI for the display
ssh -t pi@pharos.local "sudo sed -i '\$a [all]\ndtoverlay=spi0-2cs,no_miso' /boot/firmware/config.txt"

# Reboot to apply
ssh -t pi@pharos.local "sudo reboot"

# Confirm SPI is enabled
ssh -t pi@pharos.local "ls /dev/spidev0.*" # should list spidev0.0 and spidev0.1
```

### 4. Configure the environment

Copy the example environment file

```bash
cp .env.example .env
nano .env
```

Set the serial device path to the adapter name from step 2, prefixed with `/dev/serial/by-id/`

```bash
# I/O Devices
RS232=/dev/serial/by-id/DEVICE_ID_HERE
```

### 5. Deploy to the Raspberry Pi

```bash
scp compose.yaml .env pi@pharos.local:~/
```

### 6. Start PHAROS

```bash
ssh pi@pharos.local
docker compose up -d
```

### 7. Verify deployment

```bash
docker compose ps
docker compose logs -f pharos

# container unresponsive?
docker compose logs --tail 30 pharos
```

<h2> Attributions </h2>

- [Nand Reader Legs - M2.5 Nut Leg](https://www.printables.com/model/108891-nand-reader-legs-m25-nut-leg-tightening-tool) by 3k334tb
- [VT323 Font](https://fonts.google.com/specimen/VT323?preview.script=Latn) by Peter Hull
