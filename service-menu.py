#!/usr/bin/env python3
"""Open the Samsung TV (QA65Q70CAWXXY) service menu over the network."""
import os, sys, time

TV_IP = "192.168.xxx.xxx"
HERE = os.path.dirname(os.path.abspath(__file__))

try:
    from samsungtvws import SamsungTVWS
except ModuleNotFoundError:
    # Not running under the bundled venv: re-run the script with it.
    venv_py = os.path.join(HERE, "venv", "bin", "python")
    if os.path.exists(venv_py) and os.path.realpath(sys.prefix) != os.path.realpath(os.path.join(HERE, "venv")):
        os.execv(venv_py, [venv_py, "-I", os.path.abspath(__file__)] + sys.argv[1:])
    sys.exit("samsungtvws missing - run: python -m venv venv && ./venv/bin/pip install samsungtvws")

tv = SamsungTVWS(TV_IP, port=8002, token_file=os.path.join(HERE, "tv-token.txt"),
                 name="LinuxRemote", timeout=30)
for k in ["KEY_INFO", "KEY_FACTORY"]:
    tv.send_key(k); print("sent", k); time.sleep(1)
