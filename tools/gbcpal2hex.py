#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Usage: python3 gbcpal2hex.py gbc.pal > pal.hex

Convert a binary GBC palette memory dump into a text .hex palette.
Reads from stdin if the input filename is "-".
Input GBC palette colors are RGB555 encoded as little-endian %0bbbbbgggggrrrrr.
Output .hex palette colors are RGB888 encoded as ASCII "RRGGBB".

Copyright (c) 2026, Rangi42
SPDX-License-Identifier: MIT
"""

import sys

def gbc_to_rgb5(p):
	gbc = (p[1] << 8) | p[0]
	r = (gbc >>  0) & 0b11111
	g = (gbc >>  5) & 0b11111
	b = (gbc >> 10) & 0b11111
	return (r, g, b)

def rgb5_to_rgb8(c):
	r, g, b = c
	return (r * 8 + r // 4, g * 8 + g // 4, b * 8 + b // 4)

def gbcpal2hex(file):
	for pair in iter(lambda: file.read(2), b''):
		if len(pair) != 2:
			return False
		r, g, b = rgb5_to_rgb8(gbc_to_rgb5(pair))
		print(f'{r:02x}{g:02x}{b:02x}')
	return True

def main():
	if len(sys.argv) != 2:
		print(f'Usage: {sys.argv[0]} gbc.pal', file=sys.stderr)
		sys.exit(1)
	if sys.argv[1] == '-':
		filename = '<stdin>'
		filein = 0
	else:
		filename = sys.argv[1]
		filein = filename
	with open(filein, 'rb') as file:
		if not gbcpal2hex(file):
			print(f'Error converting {filename}!', file=sys.stderr)
			sys.exit(1)

if __name__ == '__main__':
	main()
