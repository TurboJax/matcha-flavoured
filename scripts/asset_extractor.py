#!/bin/python3

import argparse
import os
import shutil
import zipfile

from constants import *

def extract(mc_version: str, force: bool = False) -> bool:
    dest_dir = f"{cachedir}/{mc_version}"
    dest_file = f"{dest_dir}.jar"

    if os.path.exists(dest_dir):
        if force:
            print(f"Removing extracted assets for {mc_version}.jar")
            shutil.rmtree(dest_dir)
        else:
            print(f"{dest_dir} already exists.  Use `--force` if you wish to overwrite it.")
            return False

    os.makedirs(dest_dir, exist_ok=True)
    zipfile.ZipFile(dest_file).extractall(dest_dir)

    return True

if __name__ == "__main__":
    __parser = argparse.ArgumentParser(prog="MF_extract_assets", description=f"Extracts assets from cached client jars in the {cachedir} directory")

    __parser.add_argument("version", default=mc_version, help="the minecraft version to extract.  Defaults to the `mv_version` defined in `constants.py`")
    __parser.add_argument("-a", "--all", action="store_true", help=f"extract every version in {cachedir}")
    __parser.add_argument("-f", "--force", action="store_true", help="overwrite already extracted assets")
    __args = __parser.parse_args()

    __versions = [__args.version]

    if __args.all:
        __versions = os.listdir(cachedir)
        __versions = [x for x in __versions if x.endswith(".jar")]

    for __version in __versions:
        extract(__version, force=__args.force)

