"""Evidence Skills public tools and NHANES reproduction commands."""
from argparse import ArgumentParser
import hashlib
import json
from pathlib import Path
from time import monotonic, sleep
from urllib.error import URLError

from .sources import CASE, open_full_text, pubmed, raw_data, trials

PROTOCOL_SHA256 = "e25c00819b38718a83fffc5a5f42d82b587cf4675f2febf2218221a7e5ae9d59"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(data, path=None):
    text = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


def protocol():
    data = (CASE / "protocol.json").read_bytes()
    if hashlib.sha256(data).hexdigest() != PROTOCOL_SHA256:
        raise ValueError("Protocol changed. Review, update and revalidate the analysis before running it.")
    return json.loads(data)


def evidence(spec):
    discovery = pubmed(spec["discovery_query"])
    sleep(0.4)
    anchors = pubmed(" OR ".join(f"{pmid}[pmid]" for pmid in spec["anchor_pmids"]))
    return {"discovery": discovery, "anchors": anchors}


def command(args):
    if args.action == "pubmed":
        return write(pubmed(args.query, args.limit), args.output)
    if args.action == "trials":
        return write(trials(args.query, args.limit), args.output)
    if args.action == "full-text":
        body = open_full_text(args.pmcid)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(body)
        return None

    spec = protocol()
    if args.action == "prepare":
        raw_data(args.raw)
        return None
    directory = args.directory
    if args.action == "audit":
        from .report import audit
        return write(audit(directory, read(directory / "analysis.json"), read(directory / "evidence.json"), spec))
    if args.action == "replay":
        from .report import render
        reference = CASE / "reference"
        directory.mkdir(parents=True, exist_ok=True)
        for name in ("analysis.json", "evidence.json"):
            write(read(reference / name), directory / name)
        result = render(directory, read(directory / "analysis.json"), read(directory / "evidence.json"), spec)
        return write(result, directory / "audit.json")

    started = monotonic()
    raw = args.raw
    if args.action == "analyze":
        from .nhanes import analyze
        raw_data(raw)
        return write(analyze(raw), directory / "analysis.json")

    from .nhanes import analyze
    from .report import render
    sources = evidence(spec)
    write(sources, directory / "evidence.json")
    print(f"PubMed: {len(sources['anchors']['records'])} anchor records verified", flush=True)
    raw_data(raw)
    results = analyze(raw)
    write(results, directory / "analysis.json")
    write(render(directory, results, sources, spec), directory / "audit.json")
    print(f"Generated and audited {directory} in {monotonic() - started:.1f} seconds", flush=True)
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("pubmed", "trials"):
        child = sub.add_parser(name)
        child.add_argument("query")
        child.add_argument("--limit", type=int, choices=range(1, 51), default=15, metavar="1–50")
        child.add_argument("--output", type=Path)
    full = sub.add_parser("full-text")
    full.add_argument("pmcid")
    full.add_argument("--output", type=Path, required=True)
    for name in ("prepare", "analyze", "demo", "replay", "audit"):
        child = sub.add_parser(name)
        if name in ("prepare", "analyze", "demo"):
            child.add_argument("--raw", type=Path, default=Path(".work/nhanes/raw"))
        if name != "prepare":
            child.add_argument("--directory", type=Path, default=Path(".work/nhanes/output"))
    try:
        command(parser.parse_args())
    except (ValueError, OSError, URLError) as error:
        parser.exit(1, f"Evidence Skills: {error}\n")


if __name__ == "__main__":
    main()
