import argparse
import json
import os
import select
import socket
import struct
import time

MAGIC = 0x2112A442
BINDING_REQUEST = 0x0001
ATTR_MAPPED = 0x0001
ATTR_XOR_MAPPED = 0x0020
ATTR_CHANGE_REQUEST = 0x0003
ATTR_RESPONSE_ORIGIN = 0x802B
ATTR_OTHER_ADDRESS = 0x802C

CHANGE_IP = 0x04
CHANGE_PORT = 0x02


def build_request(flags=None):
    tid = os.urandom(12)
    attrs = b""
    if flags is not None:
        attrs = struct.pack("!HHI", ATTR_CHANGE_REQUEST, 4, flags)
    header = struct.pack("!HHI", BINDING_REQUEST, len(attrs), MAGIC)
    return header + tid + attrs, tid


def _plain_addr(v):
    port = struct.unpack("!H", v[2:4])[0]
    ip = socket.inet_ntoa(v[4:8])
    return (ip, port)


def parse_response(data, tid):
    if len(data) < 20:
        return None
    _mtype, mlen, cookie = struct.unpack("!HHI", data[:8])
    if cookie != MAGIC or data[8:20] != tid:
        return None
    res = {}
    pos = 20
    end = 20 + mlen
    while pos + 4 <= end:
        t, l = struct.unpack("!HH", data[pos:pos + 4])
        v = data[pos + 4:pos + 4 + l]
        if t == ATTR_XOR_MAPPED and l >= 8 and v[1] == 1:
            port = struct.unpack("!H", v[2:4])[0] ^ (MAGIC >> 16)
            ip = struct.unpack("!I", v[4:8])[0] ^ MAGIC
            res["mapped"] = (socket.inet_ntoa(struct.pack("!I", ip)), port)
        elif t == ATTR_MAPPED and l >= 8 and v[1] == 1 and "mapped" not in res:
            res["mapped"] = _plain_addr(v)
        elif t == ATTR_OTHER_ADDRESS and l >= 8 and v[1] == 1:
            res["other"] = _plain_addr(v)
        elif t == ATTR_RESPONSE_ORIGIN and l >= 8 and v[1] == 1:
            res["origin"] = _plain_addr(v)
        pos += 4 + ((l + 3) & ~3)
    return res


def request(sock, dest, flags=None, timeout=1.0, retries=3):
    """Send Binding Request, return (parsed, src_addr) or (None, None)."""
    msg, tid = build_request(flags)
    for _ in range(retries):
        sock.sendto(msg, dest)
        deadline = time.time() + timeout
        while True:
            left = deadline - time.time()
            if left <= 0:
                break
            r, _, _ = select.select([sock], [], [], left)
            if not r:
                break
            data, src = sock.recvfrom(2048)
            parsed = parse_response(data, tid)
            if parsed is not None:
                return parsed, src
    return None, None


def new_socket(local_port=0):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", local_port))
    return s


def test_mapping(ip1, port, alt_port, other_ip, local_port):
    s = new_socket(local_port)
    out = {"local_port": s.getsockname()[1]}
    r1, _ = request(s, (ip1, port))
    if not r1:
        s.close()
        raise RuntimeError("no response from server %s:%d" % (ip1, port))
    out["m1_ip1_p1"] = r1["mapped"]
    if other_ip is None:
        if "other" not in r1:
            s.close()
            raise RuntimeError("server did not send OTHER-ADDRESS; "
                               "pass --other-ip (is RFC5780 enabled?)")
        other_ip = r1["other"][0]
        if alt_port is None:
            alt_port = r1["other"][1]
    if alt_port is None:
        alt_port = port + 1
    out["other_ip"], out["alt_port"] = other_ip, alt_port

    r2, _ = request(s, (other_ip, port))        # other IP, same port
    r3, _ = request(s, (other_ip, alt_port))    # other IP, other port
    r4, _ = request(s, (ip1, alt_port))         # same IP, other port
    out["m2_ip2_p1"] = r2["mapped"] if r2 else None
    out["m3_ip2_p2"] = r3["mapped"] if r3 else None
    out["m4_ip1_p2"] = r4["mapped"] if r4 else None
    s.close()

    m1, m2, m3, m4 = (out["m1_ip1_p1"], out["m2_ip2_p1"],
                      out["m3_ip2_p2"], out["m4_ip1_p2"])
    if None in (m2, m3, m4):
        out["mapping"] = "UNKNOWN (missing responses)"
    elif m1 == m2 == m3 == m4:
        out["mapping"] = "EIM"
    elif m1 == m4 and m2 != m1:
        out["mapping"] = "ADM"
    else:
        out["mapping"] = "APDM"
    # extra info: is the external port equal to the local one?
    out["port_preserved"] = (m1[1] == out["local_port"])
    return out, other_ip, alt_port


def test_filtering(ip1, port, local_port=0):
    """Use a FRESH socket so that only ip1:port has been contacted."""
    s = new_socket(local_port)
    out = {"local_port": s.getsockname()[1]}
    r0, _ = request(s, (ip1, port))
    if not r0:
        s.close()
        raise RuntimeError("filtering test: no basic response")
    out["mapped"] = r0["mapped"]

    # Test: change IP + port
    r, src = request(s, (ip1, port), flags=CHANGE_IP | CHANGE_PORT,
                     timeout=1.0, retries=3)
    if r is not None and src == (ip1, port):
        s.close()
        out["filtering"] = "UNKNOWN (server ignores CHANGE-REQUEST)"
        return out
    if r is not None:
        out["got_from_other_ip_port"] = src
        out["filtering"] = "EIF"
        s.close()
        return out

    # Test: change port only
    r, src = request(s, (ip1, port), flags=CHANGE_PORT, timeout=1.0, retries=3)
    s.close()
    if r is not None and src == (ip1, port):
        out["filtering"] = "UNKNOWN (server ignores CHANGE-REQUEST)"
    elif r is not None:
        out["got_from_same_ip_other_port"] = src
        out["filtering"] = "ADF"
    else:
        out["filtering"] = "APDF"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("server_ip", help="IP1 of the coturn server")
    ap.add_argument("--port", type=int, default=3478)
    ap.add_argument("--alt-port", type=int, default=None)
    ap.add_argument("--other-ip", default=None, help="IP2 (else from OTHER-ADDRESS)")
    ap.add_argument("--local-port", type=int, default=0,
                    help="fixed local source port for the MAPPING test")
    ap.add_argument("--filter-port", type=int, default=0,
                    help="fixed local source port for the FILTERING test "
                         "(use a different port than --local-port)")
    ap.add_argument("--only", choices=["mapping", "filtering"], default=None,
                    help="run only one of the two tests")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--json", action="store_true", help="print JSON lines only")
    args = ap.parse_args()

    results = []
    other_ip, alt_port = args.other_ip, args.alt_port
    for i in range(args.runs):
        m, f = None, None
        try:
            if args.only in (None, "mapping"):
                m, other_ip, alt_port = test_mapping(
                    args.server_ip, args.port, alt_port, other_ip, args.local_port)
            if args.only in (None, "filtering"):
                f = test_filtering(args.server_ip, args.port, args.filter_port)
        except RuntimeError as e:
            print("run %d error: %s" % (i + 1, e))
            continue
        parts = []
        if m:
            parts.append(m["mapping"])
        if f:
            parts.append(f["filtering"])
        cls = " + ".join(parts)
        rec = {"run": i + 1, "class": cls, "mapping": m, "filtering": f}
        results.append(rec)
        if args.json:
            print(json.dumps(rec, default=str))
        else:
            print("--- run %d ---" % (i + 1))
            if m:
                print("  mapping tests (local port %d):" % m["local_port"])
                print("    IP1:p1 ->", m["m1_ip1_p1"])
                print("    IP2:p1 ->", m["m2_ip2_p1"])
                print("    IP2:p2 ->", m["m3_ip2_p2"])
                print("    IP1:p2 ->", m["m4_ip1_p2"])
                print("    port preserved:", m["port_preserved"])
            if f:
                print("  filtering (local port %d): %s" % (f["local_port"], f["filtering"]))
                for k in ("got_from_other_ip_port", "got_from_same_ip_other_port"):
                    if k in f:
                        print("    %s: %s" % (k, f[k]))
            print("  CLASS: %s" % cls)
        time.sleep(1)

    if args.runs > 1 and results:
        from collections import Counter
        print("\n=== summary ===")
        for k, v in Counter(r["class"] for r in results).items():
            print("%s: %d/%d" % (k, v, len(results)))


if __name__ == "__main__":
    main()