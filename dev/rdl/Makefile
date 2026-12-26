#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-27
#--------------------------------------------------------------------------------------------------
# Description  : Runs build_rdl.py with peakrdl from the venv created by
#                ../tools/peakrdl/install_peakrdl.py (run that script first).
#                - make     -> same as make rdl
#                - make rdl -> generates the RDL outputs into generated/
#                - make html-server-start -> runs make rdl, serves generated/html on
#                  http://localhost:$(HTML_PORT) and opens it in $(BROWSER)
#                  (Ctrl+C stops the server)
#                - make html-server-stop -> checks if port $(HTML_PORT) is busy and
#                  kills your http.server on it (other programs are not killed)
#--------------------------------------------------------------------------------------------------

# folder of this Makefile and the peakrdl venv (absolute, so make can be run from anywhere with -C)
HERE := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
VENV := $(HERE)../tools/peakrdl/venv

# put the venv first on PATH: build_rdl.py calls "peakrdl" through the shell, and python3 is
# then the venv's python as well
export PATH := $(VENV)/bin:$(PATH)

# web browser and port for "make html-server-start" (override on the command line, e.g. make html-server-start HTML_PORT=8081)
BROWSER   ?= firefox
HTML_PORT ?= 8000

# shell command that succeeds only if HTML_PORT is free
PORT_FREE := python3 -c "import socket; socket.socket().bind(('127.0.0.1', $(HTML_PORT)))" 2>/dev/null

.PHONY: rdl html-server-start html-server-stop

rdl:
	@test -x $(VENV)/bin/peakrdl || { echo "ERROR: peakrdl not installed - run ../tools/peakrdl/install_peakrdl.py first"; exit 1; }
	python3 $(HERE)build_rdl.py

# the html doc loads its pages with javascript, which browsers block for file:// urls, so it is
# served over http; the browser is started after a short delay so the server is up first
html-server-start: rdl
	@$(PORT_FREE) || { echo "ERROR: port $(HTML_PORT) is already in use (a previous make html-server-start still running?) - run: make html-server-stop, or: make html-server-start HTML_PORT=8001"; exit 1; }
	@echo "Serving $(HERE)generated/html on http://localhost:$(HTML_PORT) - press Ctrl+C to stop"
	@(sleep 1; $(BROWSER) http://localhost:$(HTML_PORT)/index.html >/dev/null 2>&1) &
	python3 -m http.server $(HTML_PORT) --bind 127.0.0.1 --directory $(HERE)generated/html

# only kills your own "http.server <HTML_PORT>" processes, never another program on the port
html-server-stop:
	@if $(PORT_FREE); then echo "port $(HTML_PORT) is free - no server running"; exit 0; fi; \
	pids=$$(pgrep -u "$$USER" -f "^[^ ]*python[0-9.]* -m http\.server $(HTML_PORT)( |$$)"); \
	if [ -z "$$pids" ]; then echo "ERROR: port $(HTML_PORT) is used by another program (not your http.server) - not killed"; exit 1; fi; \
	echo "port $(HTML_PORT) is busy - killing http.server pid(s): $$pids"; \
	kill $$pids; sleep 1; \
	if $(PORT_FREE); then echo "port $(HTML_PORT) is free now"; else echo "ERROR: port $(HTML_PORT) still busy"; exit 1; fi
