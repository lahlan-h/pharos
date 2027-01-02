import socket
import subprocess
from pathlib import Path
from time import sleep

import psutil

from pharos.state import State

HOTSPOT_INTERFACE = "wlan0"
HOTSPOT_NAME = "pharos-hotspot"
ETH0_CARRIER = Path("/sys/class/net/eth0/carrier")


def start_hotspot(ssid: str, password: str) -> None:
    """Begin broadcasting a joinable Wi-Fi network. Raise an exception on failure."""
    # Remove any old profile so the settings below always apply
    subprocess.run(["nmcli", "connection", "delete", HOTSPOT_NAME], check=False)

    subprocess.run(
        [
            "nmcli",
            "connection",
            "add",
            "type",
            "wifi",
            "ifname",
            HOTSPOT_INTERFACE,
            "con-name",
            HOTSPOT_NAME,
            "autoconnect",
            "no",
            "ssid",
            ssid,
            "wifi.mode",
            "ap",
            "wifi.band",
            "bg",
            "ipv4.method",
            "shared",
            "ipv6.method",
            "disabled",
            "wifi-sec.key-mgmt",
            "wpa-psk",
            "wifi-sec.proto",
            "rsn",
            "wifi-sec.pairwise",
            "ccmp",
            "wifi-sec.group",
            "ccmp",
            "wifi-sec.pmf",
            "disable",  # WPA2 only, phones can't join the WPA3 offer
            "wifi-sec.psk",
            password,
        ],
        check=True,
    )

    subprocess.run(["nmcli", "connection", "up", HOTSPOT_NAME], check=True)


def stop_hotspot() -> None:
    """Stop broadcasting"""
    subprocess.run(["nmcli", "connection", "down", HOTSPOT_NAME], check=False)


def get_hotspot_address() -> str:
    """Return the Pi's hotspot address or an empty string."""
    for address in psutil.net_if_addrs().get(HOTSPOT_INTERFACE, []):
        if address.family == socket.AF_INET:
            return address.address
    return ""


def is_cable_connected() -> bool:
    """Return True if an ethernet cable is plugged into the Pi"""
    try:
        return ETH0_CARRIER.read_text().strip() == "1"
    except OSError:
        return False


def get_ethernet_address() -> str:
    """Return eth0's IPv4 address, or an empty string if it has none."""
    for address in psutil.net_if_addrs().get("eth0", []):
        if address.family == socket.AF_INET:
            return address.address
    return ""


def watch_internet(state: State) -> None:
    """Keep state.internet_online updated. Loops forever, so run it in a background thread."""
    while True:
        state.internet_online = is_internet_online()
        sleep(2)


def is_internet_online() -> bool:
    """Return True if the Pi can reach CloudFlare server (which is on the internet...)."""
    try:
        with socket.create_connection(("1.1.1.1", 443), timeout=2):
            return True
    except OSError:
        return False
