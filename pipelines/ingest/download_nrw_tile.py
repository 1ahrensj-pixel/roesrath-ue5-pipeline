#!/usr/bin/env python3
"""
Download NRW LoD2, DGM, DOP for a given 1km tile.
Tile format e.g. 372_5639 for UTM grid.
"""
import requests
import os
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--tile', required=True, help='Tile ID e.g. 372_5639')
    args = parser.parse_args()
    # Placeholder logic - extend with actual URLs
    print(f'Downloading tile {args.tile}...')
    # TODO: Construct URLs based on NRW naming
    print('TODO: Implement actual download from opengeodata.nrw.de')

if __name__ == '__main__':
    main()