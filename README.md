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

<p> PHAORS is built around a Raspberry Pi Zero 2 W, paired with a PIM589 display hat and a WS-19635 Ethernet/USB Hub. The enclosure is 3D-printed in PETG to withstand occasional high temperatures from the device. </p>

<p align="center">
  <img src="docs/images/pharos-unit.png" style="border: 1px solid #ffffff; border-radius: 7px; padding: 12px;"/>
</p>

<h2> Requirements </h2>

### Hardware

- Raspberry Pi Zero 2 W
- PIM589 Display Hat
- WS-19635 Ethernet/USB Hub
- FX3U-24MT (OpenPLC Bootloader)
- USB to RS-232 (DB9) adapter

### Software

- Raspberry Pi OS Lite (64-bit)
- Docker Engine (steps here https://docs.docker.com/engine/install/debian/)
- SSH access to the Raspberry Pi (user `pi`, hostname `pharos`)
- Git (on your computer)

<h2> Installation Steps </h2>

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

### 3. Configure the environment

Copy the example environment file and set the serial device paths

```bash
cp .env.example .env
nano .env
```

### 4. Deploy to the Raspberry Pi

```bash
scp compose.yaml .env pi@pharos.local:~/
```

### 5. Start Pharos

```bash
ssh pi@pharos.local
docker compose up -d
```

### 6. Verify deployment

```bash
docker compose ps
docker compose logs -f pharos
```
