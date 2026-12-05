#!/usr/bin/env python3
"""Binary-patch files inside an APEX (or the original_apex of a compressed one) and re-sign it.

Every pattern must occur exactly once in its file. The payload is re-signed with a throwaway
key, which apexd accepts for a built-in APEX because it reads the public key from the APEX
itself (same mechanism as merge_multilib_apex.py). A compressed APEX comes out as a plain one,
so the caller must remove the .capex it replaces.

usage: patch_apex_files.py IN.apex|IN.capex OUT.apex AVBTOOL SIGNAPK CERT.x509.pem KEY.pk8 \
           PATH=OLDHEX=NEWHEX [PATH=OLDHEX=NEWHEX ...]
"""
import os
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_multilib_apex as apex  # noqa: E402


def main():
    source, out_apex, avbtool, signapk, cert, pk8, *specs = sys.argv[1:]
    if not specs:
        raise SystemExit("no PATH=OLDHEX=NEWHEX patch given")
    patches = []
    for spec in specs:
        path, old, new = spec.split("=")
        if len(old) != len(new):
            raise SystemExit(f"{spec}: patterns differ in length")
        patches.append((path, bytes.fromhex(old), bytes.fromhex(new)))

    with tempfile.TemporaryDirectory(prefix="apex-patch-") as tmp:
        base = source
        with zipfile.ZipFile(source) as archive:
            if "original_apex" in archive.namelist():
                base = f"{tmp}/original.apex"
                with archive.open("original_apex") as src, open(base, "wb") as dst:
                    dst.write(src.read())
        apex.rebuild(base, None, out_apex, avbtool, signapk, cert, pk8, patches)


if __name__ == "__main__":
    main()
