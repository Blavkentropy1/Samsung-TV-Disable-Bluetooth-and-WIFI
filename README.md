# Samsung – Access Service Menu &  Disable Bluetooth/Wi-Fi 

Open the hidden service (factory) menu on a Samsung Q70C over the network from Linux,
and use it to permanently disable Bluetooth and Wi-Fi.

> [!WARNING]
> **Use at your own risk.** The factory menu exposes settings that can break your TV
> or void your warranty. Only change the options listed here.

## Requirements

- Linux with Python 3
- [`samsungtvws`](https://github.com/xchwarze/samsung-tv-ws-api)
- TV and PC on the same network. **Use Ethernet** if you plan to disable Wi-Fi.

## Setup

```bash
python -m venv venv
./venv/bin/pip install samsungtvws
```

## Usage

### Open the service menu

The TV must be **fully on** (not in standby) and on the network.

```bash
./open-menu.sh
```

- **First run (or after a factory reset):** the TV asks you to **Allow** "LinuxRemote". Accept it.
- **"Connection refused":** the TV is still booting. Wait ~30 seconds and try again.
- **Don't run it while the menu is already open.** That can close it.

### Disable Bluetooth & Wi-Fi

In the service menu go to:

**FMS → Factory App Menu → Option → MRT Option**

| Setting                       | Set to  |
|-------------------------------|---------|
| `Bluetooth Support`           | `False` |
| `Bluetooth.Discoverable`      | `False` |
| `wireless_network_supported`  | `False` |

These survive restarts and Factory Resets. Set them back to `True` to turn the radios on again.

> [!CAUTION]
> A factory reset May not Undo these changes. Don't factory reset just to clear trusted devices
> (see below).

## Troubleshooting

### Clear trusted devices (bring back the Allow prompt)

**On the TV:**

1. **Settings → All Settings → Connection → External Device Manager → Device Connect Manager**
2. Open **Device List**. It shows every device you've allowed or denied.
3. Select an entry (e.g. *LinuxRemote*) → **Delete**. Repeat for each one, or use
   **Edit → Select All → Delete** if your firmware has it.

Leave **Access Notification** (same screen) **on** so new devices still get the Allow prompt.

**On the PC:**

Delete `tv-token.txt` from this folder if it exists. Otherwise the script sends a token the
TV no longer accepts. The next time you run `./open-menu.sh`, allow "LinuxRemote" again.

## Notes

- Tested on **QA65Q70CAWXXY** (Australian model). Other Q-series models may work but are untested.
- Menu names may differ slightly between firmware versions.

## Disclaimer

**By using anything in this repository, you accept full responsibility for what happens to your TV.**

- This project is provided **"as is", without warranty of any kind**, express or implied,
  including but not limited to warranties of merchantability, fitness for a particular
  purpose, and non-infringement.
- The service/factory menu is intended for Samsung technicians. Changing settings in it
  can cause **malfunctions, loss of features, or a permanently unusable ("bricked") TV**,
  and **may void your manufacturer's warranty**.
- In no event shall the author(s) be liable for any claim, damages, data loss, repair
  costs, or other liability, whether in contract, tort, or otherwise, arising from or in
  connection with the use or misuse of this information or code.
- You are responsible for complying with any laws, terms of service, or warranty
  conditions that apply to you and your device.
- Instructions may be incomplete, outdated, or wrong for your model or firmware.
  **If you're not comfortable with the risk, don't do it.**

This project is not affiliated with, endorsed by, or connected to Samsung Electronics Co., Ltd.
"Samsung" and related names are trademarks of their respective owners.
