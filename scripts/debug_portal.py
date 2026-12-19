"""Temporary: print what the portal returns, without parsing it."""
import gzip
import sys
sys.path.insert(0, "scripts")
import fetch_prices as fp

for cid in ("ramilevi", "yohananof", "osherad"):
    user, _, wanted = fp.BRANCHES[cid]
    s, token = fp.login(user)
    files = fp.list_files(s, token)
    print("==", cid, len(files), "files")
    stores = sorted(f for f in files if f.lower().startswith("stores"))
    print("  stores files:", stores[-3:])
    picks = stores[-1:] + [fp.latest_full(files, wanted[0]) or ""]
    for name in filter(None, picks):
        r = s.get(fp.PORTAL + "/file/d/" + name, timeout=300)
        raw = r.content
        print("  %s  HTTP %s  %s  %d bytes" % (name, r.status_code,
              r.headers.get("Content-Type"), len(raw)))
        print("    first bytes:", raw[:80])
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
            print("    after gunzip:", raw[:120])
        try:
            fp.parse_xml(raw)
            print("    parses OK")
        except Exception as e:
            print("    parse error:", e)
