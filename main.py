#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters — Wi-Fi network name entry.

The bounty asks for a single Wi-Fi network name, 32 characters or fewer,
that lands a joke and implies a whole story in the few words a passer-by
sees in a phone's network list.

The chosen name: My_Ex_Took_The_Password (23 characters).
The whole story in one SSID: the breakup happened, the ex walked out,
and they took the Wi-Fi password with them — so the network itself is
now a locked door the owner cannot open. The punch is the last word:
the password, the one thing you need to get back in, is gone with them.
"""
import os

SSID = "My_Ex_Took_The_Password"


def main() -> None:
    assert len(SSID) <= 32, f"SSID is {len(SSID)} chars, over the 32 cap"
    print(SSID)
    print(f"({len(SSID)} characters, cap 32)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SSID + "\n")


if __name__ == "__main__":
    main()
