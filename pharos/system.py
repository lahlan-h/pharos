import subprocess


def reboot_pi() -> None:
    """Restart the Pi. Raise an exception on failure."""
    subprocess.run(
        [
            "dbus-send",
            "--system",
            "--print-reply",
            "--dest=org.freedesktop.login1",
            "/org/freedesktop/login1",
            "org.freedesktop.login1.Manager.Reboot",
            "boolean:false",
        ],
        check=True,
    )
