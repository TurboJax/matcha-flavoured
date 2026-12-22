#!/bin/python3

# !!IMPORTANT!! All global variables should have "__" prefix so they don't get included in the functions
import argparse
import csv
import asset_extractor
import os
import requests

from constants import *

def parse_version_db(version_catalog: str):
	download_db = {}

	# Loading the list of version jars
	with open(version_catalog, "r") as file:
		reader = csv.reader(file)
		for row in reader:
			if row[0].startswith("#"):
				continue

			download_db[row[0]] = row[1]

	return download_db

def get_version(mc_version: str, versions, force: bool = False) -> bool:
	link = versions[mc_version]
	dest_file = f"{cachedir}/{mc_version}.jar"

	if os.path.isdir(dest_file):
		print(f"{dest_file} already exists as a folder!", end=("`-f` does not remove folders.\n" if force else "\n"))
		return False

	if not force and os.path.exists(dest_file):
		print(f"{mc_version} is already cached.  Use `--force` if you wish to overwrite it.")
		return False

	print(f"Downloading {dest_file}")

	resp = requests.get(link, stream=True)
	resp.raise_for_status()

	total_size = int(resp.headers.get("content-length", 0))
	cur_size = 0

	with open(dest_file, "wb") as file:
		for chunk in resp.iter_content(chunk_size=1024):
			if not chunk:
				break

			cur_size += file.write(chunk)

			print(f"{(cur_size / total_size * 100):.2f}%",end="\r")

	print(f"\nDownloaded {dest_file}")
	
	return True

if __name__ == "__main__":
	__parser = argparse.ArgumentParser(prog="MF_asset_getter", description="Downloads official mojang resource/data packs to be modified or used as a reference during updates.")

	__parser.add_argument("version", nargs="?", default=mc_version, help="the minecraft version to download.  Must be in `versions.csv`.  Defaults to the `mv_version` defined in `constants.py`")
	__parser.add_argument("-a", "--all", action="store_true", help="download every version in `versions.csv`")
	__parser.add_argument("-e", "--extract", action="store_true", help="extract downloaded versions")
	__parser.add_argument("-E", "--extract-force", action="store_true", help="forcefully extract downloaded versions")
	__parser.add_argument("-f", "--force", action="store_true", help="overwrite already cached versions")
	__args = __parser.parse_args()

	__version_catalog_file = "versions.csv"
	__version_catalog = parse_version_db(__version_catalog_file)

	# Creating the cachedir if it doesn't exist
	if not os.path.exists(cachedir):
		os.mkdir(cachedir)

	# If the jar for the current version hasn't been downloaded, download it.
	# If the `--all` flag is used, all versions in the cache will be downloaded
	# If the `--force` flag is used, existing versions will be overwritten

	__versions = [x for x in __version_catalog]

	if not __args.all:
		if __args.version not in __version_catalog:
			print(f"{__args.version} not found in {__version_catalog_file}.  Cannot download the client.jar")
			exit()

		__versions = [__args.version]

	for __version in __versions:
		get_version(__version, __version_catalog, force=__args.force)

		# Unzipping the file
		asset_extractor.extract(__version, force=__args.force or __args.extract_force)