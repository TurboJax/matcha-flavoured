#!/bin/python3

import argparse
import os

from constants import *

if __name__ == "__main__":
    __parser = argparse.ArgumentParser(prog="MF_update_enchantments", description="Updates the vanilla enchantments with any changes that may have been made in an update.")

    if not os.path.exists(f"{cachedir}/{mc_version}"):
        print(f"Version {mc_version} isn't cached.  Run `download")
