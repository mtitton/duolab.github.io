import base64
import hashlib
import posixpath
import paramiko
import os
from pathlib import Path

# Publish only known web assets, never repository metadata or secrets.
root = Path.cwd()
allowed = {".html", ".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".webmanifest", ".xml", ".woff", ".woff2", ".avif"}
files = [p for p in root.iterdir() if p.is_file() and (p.suffix.lower() in allowed or p.name in {"robots.txt", ".htaccess"})]
for folder in ("assets", "desenvolvimento-mobile", "sistemas-web", "ux-ui-design", "mvp", "integracoes", "manutencao", "projetos"):
    files.extend(p for p in (root / folder).rglob("*") if p.is_file() and not p.is_symlink() and p.suffix.lower() in allowed)
files = [p for p in files if not p.is_symlink()]
assert (root / "index.html").is_file()
# Upload entry page last to minimize partial-version exposure.
files.sort(key=lambda p: (p.name == "index.html", str(p)))
host, user, password = (os.environ.get(k, "") for k in ("FTP_SERVER", "FTP_USERNAME", "FTP_PASSWORD"))
if not all((host, user, password)):
    raise SystemExit("Missing FTP secrets.")
# Pin the ED25519 fingerprint observed during the successful SSH login.
expected = "SHA256:rJWviXeGW7p3XecQgpua8flSYS7pipTqPC8blgfAO/c"
transport = paramiko.Transport((host, 22))
try:
    transport.get_security_options().key_types = ["ssh-ed25519"]
    transport.start_client(timeout=40)
    key = transport.get_remote_server_key()
    actual = "SHA256:" + base64.b64encode(hashlib.sha256(key.asbytes()).digest()).decode().rstrip("=")
    if actual != expected:
        raise SystemExit("SSH host fingerprint mismatch; verify with Locaweb before changing the pin.")
    transport.auth_password(user, password, fallback=False)
    with paramiko.SFTPClient.from_transport(transport) as sftp:
        sftp.chdir("public_html")
        base = sftp.getcwd()
        for file in files:
            rel = file.relative_to(root)
            directory = base
            for part in rel.parts[:-1]:
                directory = posixpath.join(directory, part)
                try:
                    sftp.stat(directory)
                except FileNotFoundError:
                    sftp.mkdir(directory)
            remote = posixpath.join(base, rel.as_posix())
            sftp.put(str(file), remote, confirm=True)
            print("Published:", rel.as_posix())
finally:
    transport.close()
print("Upload completed; DNS and HTTPS must be checked separately.")
