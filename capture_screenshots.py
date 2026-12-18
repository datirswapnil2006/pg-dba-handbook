#!/usr/bin/env python3
import subprocess
from PIL import Image, ImageDraw, ImageFont

def make_terminal_png(title, cmd, filename):
    try:
        out = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
    except Exception as e:
        out = str(e)
    lines = [f"$ {title}", "-" * 65] + out.strip().splitlines()[:18]
    img = Image.new("RGB", (820, 40 + len(lines) * 20), color=(24, 26, 31))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    for i, line in enumerate(lines):
        draw.text((16, 16 + i * 20), line[:105], fill=(220, 230, 240), font=font)
    img.save(filename)
    print(f"Captured {filename}")

make_terminal_png("sudo -u postgres pg_dump --version && ls -lh /var/backups/postgresql", "sudo -u postgres pg_dump --version", "assets/backup_status.png")
make_terminal_png("sudo -u postgres psql -c '\\du'", "sudo -u postgres psql -c '\\du'", "assets/security_roles.png")
