import ftplib
import os
import ssl
from pathlib import Path

# Publish only known web assets, never repository metadata or secrets.
root = Path.cwd()
allowed = {".html", ".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".webmanifest", ".xml", ".woff", ".woff2", ".avif"}
files = [p for p in root.iterdir() if p.is_file() and (p.suffix.lower() in allowed or p.name == "robots.txt")]
for folder in ("assets",):
    files.extend(p for p in (root / folder).rglob("*") if p.is_file() and not p.is_symlink() and p.suffix.lower() in allowed)
files = [p for p in files if not p.is_symlink()]
assert (root / "index.html").is_file()
# Upload entry page last to minimize partial-version exposure.
files.sort(key=lambda p: (p.name == "index.html", str(p)))
host, user, password = (os.environ.get(k, "") for k in ("FTP_SERVER", "FTP_USERNAME", "FTP_PASSWORD"))
if not all((host, user, password)):
    raise SystemExit("Missing FTP secrets.")
with ftplib.FTP_TLS(context=ssl.create_default_context(), timeout=40) as ftp:
    ftp.connect(host, 21)
    ftp.auth()
    ftp.login(user, password)
    ftp.prot_p()
    ftp.set_pasv(True)
    ftp.cwd("public_html")
    base = ftp.pwd()
    for file in files:
        rel = file.relative_to(root)
        ftp.cwd(base)
        for part in rel.parts[:-1]:
            try:
                ftp.cwd(part)
            except ftplib.error_perm:
                ftp.mkd(part)
                ftp.cwd(part)
        with file.open("rb") as data:
            ftp.storbinary("STOR " + rel.name, data)
        print("Published:", rel.as_posix())
print("Upload completed; DNS and HTTPS must be checked separately.")
