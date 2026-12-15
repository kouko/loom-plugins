"""Read one public resource as untrusted text without installing anything."""

import argparse
import json
import os
import signal
import tempfile
from contextlib import contextmanager
from http.client import HTTPException, HTTPSConnection
from pathlib import Path
from urllib.parse import urlsplit

QUERIES = (
    "pptx", "dbt", "blender", "json-canvas", "mlx", "icon-composer",
    "slide-deck", "llm-evaluation", "redshift",
)
RAW = "https://raw.githubusercontent.com/"
BAOYU = RAW + "JimLiu/baoyu-skills/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-slide-deck/"
SOURCES = {
    "handoff": RAW + "mattpocock/skills/665a2d04a818b88e57e5f535f958794134857c25/"
        "skills/productivity/handoff/SKILL.md",
    "react-best-practices": RAW + "vercel-labs/agent-skills/18e8440f8e9eebe072fe1617bf19af957e942a97/"
        "skills/react-best-practices/SKILL.md",
    "camerax": RAW + "android/skills/be1f7881aa19e20341208930ef7527eaca102d83/"
        "camera/camerax/SKILL.md",
    "gke-basics": RAW + "google/skills/1bf529fd23fc06d88de3e12fba66a9dc5afea3b8/"
        "skills/cloud/gke-basics/SKILL.md",
    "app-store-compliance": RAW + "mjmirza/app-store-compliance/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/"
        "directory/app-store-compliance/skills/app-store-compliance/SKILL.md",
    "kicad": RAW + "aklofas/kicad-happy/6b9767e19979cdef91631573753b1547efdbeab9/"
        "skills/kicad/SKILL.md",
    "art-bible": RAW + "Donchitos/Claude-Code-Game-Studios/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/"
        ".claude/skills/art-bible/SKILL.md",
    "supabase-postgres-best-practices": RAW + "supabase/agent-skills/c9be0e931b7930f7d02126d04774d904c381e7d7/"
        "skills/supabase-postgres-best-practices/SKILL.md",
    "analyze": RAW + "anthropics/knowledge-work-plugins/f25a35d97b8f776bae5361a19172c4d23b7694d6/"
        "data/skills/analyze/SKILL.md",
    "verl": RAW + "Orchestra-Research/AI-Research-SKILLs/773a52944ba4747a18bd4ae9ade53fff041adcbc/"
        "06-post-training/verl/SKILL.md",
    "filesystem-context": RAW + "muratcankoylan/Agent-Skills-for-Context-Engineering/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/"
        "skills/filesystem-context/SKILL.md",
    "design": RAW + "nextlevelbuilder/ui-ux-pro-max-skill/8b1c52645dde6310ec1e2635b26ee59cd54a28c1/"
        ".claude/skills/design/SKILL.md",
    "reverse-any-video": RAW + "heygen-com/hyperframes/3b13ee8c26e23c803dec9952694b0cca7886d187/"
        "skills/reverse-any-video/SKILL.md",
    "academic-paper": RAW + "Imbad0202/academic-research-skills/0983e54ae19102eaedf3e392bc23fd8f1880cc15/"
        "academic-paper/SKILL.md",
    "udl-lesson-auditor": RAW + "GarethManning/education-agent-skills/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/"
        "skills/inclusive-design/udl-lesson-auditor/SKILL.md",
    "interview-script": RAW + "phuryn/pm-skills/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/"
        "pm-product-discovery/skills/interview-script/SKILL.md",
    "ads": RAW + "coreyhaines31/marketingskills/913b9028f33948979784d5fe012f604d42eb9b7c/"
        "skills/ads/SKILL.md",
    "ic-memo": RAW + "anthropics/financial-services/18162e3e891fc005e5e44523e392e73a1a202da8/"
        "plugins/agent-plugins/valuation-reviewer/skills/ic-memo/SKILL.md",
    "onboarding": RAW + "anthropics/knowledge-work-plugins/f25a35d97b8f776bae5361a19172c4d23b7694d6/"
        "human-resources/skills/onboarding/SKILL.md",
    "brief": RAW + "anthropics/knowledge-work-plugins/f25a35d97b8f776bae5361a19172c4d23b7694d6/"
        "legal/skills/brief/SKILL.md",
    "gws-calendar-agenda": RAW + "googleworkspace/cli/8e945eed02a8230af122ec6247cc218d28c1f1ce/"
        "skills/gws-calendar-agenda/SKILL.md",
    "blender-modeling": RAW + "roble3/cc-blender-skill/a2634b588e80265e796aa53f8ab178d75105c2af/"
        "plugin/skills/blender-modeling/SKILL.md",
    "aas-blender-modeler": RAW + "sickn33/agentic-awesome-skills/0a7264cf3e0d3adf01210c0d9ce42031a9a67cf4/"
        "skills/blender-modeler/SKILL.md",
    "arjun988-blender-modeler": RAW + "arjun988/blender-skills/7b6c2b12b00c9774d4e504f785db32ce9761f250/"
        ".claude/skills/blender-modeler/SKILL.md",
    "composio-pptx": RAW + "ComposioHQ/awesome-claude-skills/be2a406907dbc61b73e6827ded415c96139d13a2/"
        "document-skills/pptx/SKILL.md",
    "baoyu-slide-deck": BAOYU + "SKILL.md",
    "outline-template": BAOYU + "references/outline-template.md",
    "pptx": RAW + "anthropics/skills/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md",
    "json-canvas": RAW + "obsidianmd/obsidian-skills/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/"
                         "plugins/obsidian/skills/json-canvas/SKILL.md",
    "adding-dbt-unit-test": RAW + "dbt-labs/dbt-agent-skills/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/"
                                  "skills/dbt/skills/adding-dbt-unit-test/SKILL.md",
    "blender-modeler": RAW + "calebrisc/blender-modeler/c8f245982108e2627972768d4311cbe172b58137/SKILL.md",
    "mlx": RAW + "itsmostafa/llm-engineering-skills/c364a15d5138e3240a360b919a757249ab3e5cd9/skills/mlx/SKILL.md",
    "icon-composer": RAW + "al1h3n/apple-skills/fd891f302d01b2a70ff4a238a0c6857135f9ba80/skills/icon-composer/SKILL.md",
}
LIMIT = 256 * 1024


def _fetch(url, media_type):
    parts = urlsplit(url)
    # CONNECT carries no credentials. TLS still verifies the fixed origin.
    proxy = urlsplit(os.getenv("https_proxy", os.getenv("HTTPS_PROXY", "")))
    if proxy.scheme == "http" and proxy.hostname and proxy.username is None:
        connection = HTTPSConnection(proxy.hostname, proxy.port or 80, timeout=10)
        connection.set_tunnel(parts.hostname, 443)
    else:
        connection = HTTPSConnection(parts.hostname, timeout=10)
    try:
        connection.request("GET", parts.path + ("?" + parts.query if parts.query else ""))
        response = connection.getresponse()
        if response.status != 200 or response.headers.get_content_type() != media_type:
            raise ValueError("unexpected response")
        data = response.read(LIMIT + 1)
        if not data or len(data) > LIMIT or b"\0" in data:
            raise ValueError("invalid document")
        # HTTPResponse.read(amount) can return a short body without an exception.
        if "Content-Length" in response.headers and int(response.headers["Content-Length"]) != len(data):
            raise ValueError("incomplete document")
        if media_type == "application/json":
            json.loads(data.decode("utf-8"))
        return data
    finally:
        connection.close()


@contextmanager
def _defer_cancellation():
    # The CLI is single-threaded. Keep network I/O interruptible, but let the
    # bounded local copy finish cleanup before reporting either signal.
    cancelled = False

    def defer(signum, frame):
        nonlocal cancelled
        cancelled = True

    previous = {}
    try:
        for event in (signal.SIGINT, signal.SIGTERM):
            previous[event] = signal.signal(event, defer)
        yield
    finally:
        for event, handler in previous.items():
            signal.signal(event, handler)
    if cancelled:
        raise KeyboardInterrupt


@_defer_cancellation()
def _read_temporary(data):
    directory = Path(tempfile.mkdtemp(prefix="loom-source-"))
    copy = directory / "source.txt"
    try:
        copy.write_bytes(data)
        return {"text": copy.read_bytes().decode("utf-8"), "untrusted": True}
    finally:
        try:
            copy.unlink(missing_ok=True)
            directory.rmdir()
            if os.path.lexists(directory):
                raise OSError
        except OSError as error:
            raise RuntimeError(f"Check and remove only this task's temporary copy in {directory}") from error


class _PublicArguments(argparse.ArgumentParser):
    def error(self, message):
        # argparse normally echoes the rejected input, which could be private.
        print(json.dumps({"error": "Invalid request. See --list for public terms and keys."}))
        self.exit(2)


def main():
    """Serve one CLI request and print a JSON inventory, untrusted result or error.

    Return 0 on success, 1 on offline refusal or failure, and 130 on cancellation
    during retrieval. Invalid arguments print a JSON error and exit with code 2.
    """
    parser = _PublicArguments(allow_abbrev=False)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--list", action="store_true")
    action.add_argument("--search", choices=QUERIES)
    action.add_argument("--read", choices=SOURCES)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    if args.list:
        print(json.dumps({"queries": QUERIES, "sources": SOURCES}))
        return 0
    if args.offline:
        print(json.dumps({"error": "Offline. No request made."}))
        return 1

    if args.search:
        # Verified with --search pptx at https://skills.sh/api/search?q=pptx&limit=5
        # GET returned 200 application/json with query and a skills array of
        # records containing source and skillId. Treat the whole body as data.
        url = f"https://skills.sh/api/search?q={args.search}&limit=5"
        media_type = "application/json"
    else:
        url = SOURCES[args.read]
        media_type = "text/plain"
    try:
        result = _read_temporary(_fetch(url, media_type))
    except KeyboardInterrupt:
        print(json.dumps({"error": "Cancelled"}))
        return 130
    except RuntimeError as error:
        print(json.dumps({"error": str(error)}))
        return 1
    except (HTTPException, OSError, ValueError):
        print(json.dumps({"error": "Source unavailable or invalid", "url": url}))
        return 1
    print(json.dumps({"url": url, **result}))
    return 0


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    raise SystemExit(main())
