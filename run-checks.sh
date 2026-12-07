#!/usr/bin/env sh
# Project check command. Runs the stdlib unittest discovery.
exec python3 -m unittest discover -s tests -t . -v
