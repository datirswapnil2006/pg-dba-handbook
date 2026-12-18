#!/usr/bin/env bash
set -euo pipefail
sudo apt-get update -y
sudo apt-get install -y pandoc weasyprint python3-pil
python3 ./capture_screenshots.py
pandoc dba_handbook.md -s --metadata title="PostgreSQL Mini DBA Handbook" -o dba_handbook.html
pandoc dba_handbook.md --pdf-engine=weasyprint --metadata title="PostgreSQL Mini DBA Handbook" -o dba_handbook.pdf
ls -lh dba_handbook.md dba_handbook.html dba_handbook.pdf assets/
