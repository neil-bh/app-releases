"""applib: the shared part of tools/publish and tools/check (docs/RELEASES.md is the contract). Standard library only.

Every app lives in apps/<id>/:
  app.json        who it is: {id, name, platform, ext, asset_name, tag?, asset?, min_os?, summary}
  README.md       what it is and how to install it; its "Latest" line is written by tools/publish
  CHANGELOG.json  {app: <id>, entries: [{version, date, title, notes[], version_name?}]}, newest first
  CHANGELOG.md    the same as a page people can read, written by tools/publish
  latest.json     {app, version, tag, asset, url, sha256, size, date, notes_title, min_os?} once something is published
  sidestore.json  an iPhone app's SideStore/AltStore source (app.json "sidestore"), written by tools/publish
The binaries themselves are GitHub Release assets, never committed.
"""
import datetime
import hashlib
import json
import html
import os
import plistlib
import re
import shutil
import subprocess
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPO = os.environ.get("APP_RELEASES_REPO") or "neil-bh/app-releases"
BRANCH = "main"
ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{1,40}")
VER_RE = re.compile(r"\d{1,9}(\.\d{1,6}){0,3}")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
SHA_RE = re.compile(r"[0-9a-f]{64}")
EXT_RE = re.compile(r"[a-z0-9]{1,8}")
VNAME_RE = re.compile(r"[0-9A-Za-z][0-9A-Za-z.+-]{0,23}")  # a version as people know it: 2.4.0
NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,60}")
DEFAULT_TAG = "{id}-v{version}"
DEFAULT_ASSET = "{asset_name}-{version}.{ext}"
LATEST_KEYS = ("app", "version", "tag", "asset", "url", "sha256", "size", "date", "notes_title")
INDEX_START, INDEX_END = "<!-- index:start (tools/publish writes this table) -->", "<!-- index:end -->"
LATEST_START, LATEST_END = "<!-- latest:start (tools/publish writes this line) -->", "<!-- latest:end -->"
MAX_SIZE = 500 * 1048576
SIDESTORE_KEYS = ("bundle_id", "developer", "subtitle", "description", "tint", "website")
LOGO_PX = 64  # the logo column of the home table: small enough to leave a phone its words
SIDESTORE_KEPT = 5  # versions kept in a source, so a player can go back


class Problem(Exception):
    pass


# ------------------------------------------------------------------------------------------------ versions and files
def vkey(v):
    return tuple(int(x) for x in str(v).split("."))


def vcmp(a, b):
    x, y = vkey(a), vkey(b)
    n = max(len(x), len(y))
    x, y = x + (0,) * (n - len(x)), y + (0,) * (n - len(y))
    return (x > y) - (x < y)


def app_dir(app_id, root=ROOT):
    return os.path.join(root, "apps", app_id)


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj):
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def app_ids(root=ROOT):
    d = os.path.join(root, "apps")
    return sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))) if os.path.isdir(d) else []


def load_app(app_id, root=ROOT):
    if not ID_RE.fullmatch(app_id or ""):
        raise Problem(f"{app_id!r} is not an app id (lower case, digits and dashes)")
    p = os.path.join(app_dir(app_id, root), "app.json")
    try:
        a = read_json(p)
    except FileNotFoundError:
        raise Problem(f"no app {app_id!r}: apps/{app_id}/app.json is missing (known: {', '.join(app_ids(root)) or 'none'})")
    except ValueError as e:
        raise Problem(f"apps/{app_id}/app.json is not JSON: {e}")
    errs = check_app(a, app_id)
    if errs:
        raise Problem(f"apps/{app_id}/app.json: " + "; ".join(errs))
    return a


def check_app(a, app_id):
    errs = []
    if not isinstance(a, dict):
        return ["not an object"]
    if a.get("id") != app_id:
        errs.append(f"id must be {app_id!r}")
    for k in ("name", "platform", "summary"):
        if not isinstance(a.get(k), str) or not a[k].strip():
            errs.append(f"{k} must be a non-empty string")
    if not EXT_RE.fullmatch(str(a.get("ext", ""))):
        errs.append("ext must be a file extension (apk, exe, ...)")
    if not NAME_RE.fullmatch(str(a.get("asset_name", ""))):
        errs.append("asset_name must be a plain file name stem")
    for k in ("tag", "asset"):
        if k in a and (not isinstance(a[k], str) or "{version}" not in a[k]):
            errs.append(f"{k} must be a template containing {{version}}")
    if "min_os" in a and not isinstance(a["min_os"], str):
        errs.append("min_os must be a string")
    e = a.get("earlier", [])
    if not isinstance(e, list) or not all(isinstance(x, dict) and all("{version}" in str(x.get(k, "")) for k in ("tag", "asset")) for x in e):
        errs.append("earlier must be a list of {tag, asset} templates containing {version}")
    m = a.get("mirror", [])
    if not isinstance(m, list) or not all(isinstance(x, str) and ID_RE.fullmatch(x) and x != app_id for x in m):
        errs.append("mirror must be a list of other app ids")
    errs += check_links(a.get("links", []), "links")
    errs += check_links(a.get("download_links", []), "download_links")
    errs += check_links(a.get("play_links", []), "play_links")
    if "featured" in a and not isinstance(a["featured"], bool):
        errs.append("featured must be true or false")
    for k in ("download_label", "listed_with"):
        if k in a and (not isinstance(a[k], str) or not a[k].strip()):
            errs.append(f"{k} must be a non-empty string")
    if a.get("listed_with") == app_id:
        errs.append("listed_with must be another app's id")
    if "sidestore" in a:
        s = a["sidestore"]
        if a.get("ext") != "ipa":
            errs.append("sidestore is for .ipa apps only")
        if not isinstance(s, dict) or not all(isinstance(s.get(k), str) and s[k].strip() for k in SIDESTORE_KEYS):
            errs.append("sidestore needs " + ", ".join(SIDESTORE_KEYS))
    if "superseded_by" in a and (not isinstance(a["superseded_by"], str) or not ID_RE.fullmatch(a["superseded_by"])):
        errs.append("superseded_by must be an app id")
    return errs


def tag_for(a, version):
    return a.get("tag", DEFAULT_TAG).format(id=a["id"], version=version)


def asset_for(a, version):
    return a.get("asset", DEFAULT_ASSET).format(id=a["id"], version=version, asset_name=a["asset_name"], ext=a["ext"])


def url_for(tag, asset, repo=REPO):
    return f"https://github.com/{repo}/releases/download/{tag}/{asset}"


def readme_url(app_id, repo=REPO):
    return f"https://github.com/{repo}/blob/{BRANCH}/apps/{app_id}/README.md"


def raw_latest_url(app_id, repo=REPO):
    return f"https://raw.githubusercontent.com/{repo}/{BRANCH}/apps/{app_id}/latest.json"


# ------------------------------------------------------------------------------------------------ changelog
def check_changelog(doc, app_id):
    """Problems with a CHANGELOG.json, as sentences ([] when it is fine)."""
    if not isinstance(doc, dict) or not isinstance(doc.get("entries"), list):
        return ["not {app, entries: [...]}"]
    errs = []
    if doc.get("app") != app_id:
        errs.append(f"app must be {app_id!r}, not {doc.get('app')!r}")
    seen, prev = set(), None
    for i, e in enumerate(doc["entries"]):
        where = f"entry {i + 1}"
        if not isinstance(e, dict):
            errs.append(f"{where} is not an object")
            continue
        v = str(e.get("version", ""))
        if not VER_RE.fullmatch(v):
            errs.append(f"{where}: version {v!r} is not numbers and dots")
            continue
        if v in seen:
            errs.append(f"{where}: version {v} appears twice")
        seen.add(v)
        if prev is not None and vcmp(v, prev) >= 0:
            errs.append(f"{where}: {v} is not older than {prev} (newest first)")
        prev = v
        if not DATE_RE.fullmatch(str(e.get("date", ""))):
            errs.append(f"{where} ({v}): date must be YYYY-MM-DD")
        if not isinstance(e.get("title"), str) or not e["title"].strip():
            errs.append(f"{where} ({v}): no title")
        n = e.get("notes")
        if not isinstance(n, list) or not all(isinstance(x, str) for x in n):
            errs.append(f"{where} ({v}): notes must be a list of strings")
        if "version_name" in e and not (isinstance(e["version_name"], str) and VNAME_RE.fullmatch(e["version_name"])):
            errs.append(f"{where} ({v}): version_name must be a short version such as 2.4.0")
    return errs


def normalise_changelog(doc, app_id):
    """A source changelog (each project names its app its own way: "windows", "tunnel", ...) as this repo's: the app
    is the repo's id, and only the contract's fields are kept."""
    if not isinstance(doc, dict) or not isinstance(doc.get("entries"), list):
        raise Problem("the changelog is not {app, entries: [...]}")
    out = {"app": app_id, "entries": []}
    for e in doc["entries"]:
        if isinstance(e, dict):
            out["entries"].append({"version": str(e.get("version", "")), "date": str(e.get("date", "")),
                                   "title": e.get("title"), "notes": e.get("notes") if e.get("notes") is not None else []})
            if e.get("version_name") is not None:  # optional: the version as people know it (docs/RELEASES.md)
                out["entries"][-1]["version_name"] = e["version_name"]
    return out


def keep_names(changelog, published):
    """Gives entries the version_name the published CHANGELOG.json has for them, when the caller's changelog has none."""
    try:
        old = read_json(published)
    except (OSError, ValueError):
        return
    for e in changelog["entries"]:
        name = version_name(old, e["version"])
        if name and "version_name" not in e:
            e["version_name"] = name


def version_name(changelog, version):
    """The name people know a version by (a CHANGELOG entry's optional "version_name"), or None. The feed's own
    `version` is what installed apps compare, so it may be a build number that means nothing to a person."""
    for e in (changelog or {}).get("entries") or []:
        if isinstance(e, dict) and str(e.get("version")) == str(version):
            n = e.get("version_name")
            return n if isinstance(n, str) and VNAME_RE.fullmatch(n) and n != str(version) else None
    return None


MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")


def nice_date(d, short=True):
    """2026-12-29 as "29 Dec 2026" ("29 December 2026" when not short); anything else comes back as it is."""
    if not DATE_RE.fullmatch(str(d)):
        return str(d)
    y, m, day = (int(x) for x in d.split("-"))
    if not 1 <= m <= 12:
        return d
    return f"{day} {MONTHS[m - 1][:3] if short else MONTHS[m - 1]} {y}"


def release_title(a, version, changelog=None):
    """The title of a GitHub release: the app and the version people know, with the feed's number when they differ."""
    n = version_name(changelog, version)
    return f"{a['name']} {n} (build {version})" if n else f"{a['name']} {version}"


def changelog_page(a, changelog, others=()):
    """apps/<id>/CHANGELOG.md: CHANGELOG.json as a page people can read. `others` are the apps that share its row
    (the same app for another system), each with its own page."""
    out = [f"# What's new in {a['name']}", "",
           "<!-- Written by tools/publish from CHANGELOG.json. Do not edit: the next release replaces it. -->", ""]
    nav = [f"[About {a['name']}](README.md)", "[All apps](../../README.md#the-apps-and-projects)"]
    out += [" · ".join(nav), ""]
    if others:
        system = lambda x: DOWNLOAD_FOR.get(x["ext"], x["platform"])
        out += [f"These are the {system(a)} releases. " + " ".join(
            f"{system(o)}: [what's new](../{o['id']}/CHANGELOG.md)." for o in others), ""]
    entries = [e for e in changelog.get("entries") or [] if isinstance(e, dict)]
    if not entries:
        out += ["Nothing published yet.", ""]
    for e in entries:
        v, n = str(e.get("version", "")), version_name(changelog, e.get("version"))
        out += [f"## {n or v} · {nice_date(str(e.get('date', '')), short=False)}", ""]
        notes = [x.strip() for x in e.get("notes") or [] if isinstance(x, str) and x.strip()]
        title = (e.get("title") or "").strip()
        if title and title not in notes:
            out += [f"**{md_text(title)}**", ""]
        out += [f"- {md_text(x)}" for x in notes]
        if n:
            out += ["" if notes else None, f"Build {v}."]
        out += [""]
    return "\n".join(x for x in out if x is not None).rstrip("\n") + "\n"


def md_text(s):
    """Plain words made safe inside Markdown: nothing in a release note may turn into markup. A web address made only
    of harmless characters stays as it is, because GitHub would put the backslashes into its link."""
    url = r"(https?://[A-Za-z0-9./_#?=&%+~-]+)"
    if re.search(url, s):
        return "".join(x if i % 2 else md_text(x) for i, x in enumerate(re.split(url, s)))
    return re.sub(r"([\\`*_\[\]<>|~#])", r"\\\1", html.escape(s, quote=False).replace("&lt;", "<").replace("&gt;", ">"))


def notes_text(entry, full):
    if not full:
        return entry["title"]
    return "\n".join([f"**{entry['title']}**", ""] + [f"- {n}" for n in entry["notes"]])


# ------------------------------------------------------------------------------------------------ latest.json
def check_latest(l, a, changelog=None, repo=REPO):
    if not isinstance(l, dict):
        return ["not an object"]
    errs = [f"missing {k}" for k in LATEST_KEYS if k not in l]
    if errs:
        return errs
    v = str(l["version"])
    if l["app"] != a["id"]:
        errs.append(f"app must be {a['id']!r}")
    if not VER_RE.fullmatch(v):
        errs.append(f"version {v!r} is not numbers and dots")
        return errs
    # a release made before the app changed id keeps its tag and file name (app.json "earlier")
    before = [(e["tag"].format(version=v), e["asset"].format(version=v)) for e in a.get("earlier", [])]
    if (l["tag"], l["asset"]) not in before:
        if l["tag"] != tag_for(a, v):
            errs.append(f"tag must be {tag_for(a, v)!r}")
        if l["asset"] != asset_for(a, v):
            errs.append(f"asset must be {asset_for(a, v)!r}")
    if l["url"] != url_for(l["tag"], l["asset"], repo):
        errs.append(f"url must be {url_for(l['tag'], l['asset'], repo)}")
    if not SHA_RE.fullmatch(str(l["sha256"])):
        errs.append("sha256 must be 64 lower-case hex digits")
    if not isinstance(l["size"], int) or isinstance(l["size"], bool) or not 0 < l["size"] <= MAX_SIZE:
        errs.append("size must be a positive whole number of bytes")
    if not DATE_RE.fullmatch(str(l["date"])):
        errs.append("date must be YYYY-MM-DD")
    if "min_os" in l and not isinstance(l["min_os"], str):
        errs.append("min_os must be a string")
    if changelog is not None:
        ents = changelog.get("entries") or []
        if not ents or str(ents[0].get("version")) != v:
            errs.append(f"version {v} is not the newest CHANGELOG entry ({ents[0].get('version') if ents else 'none'})")
        elif l["notes_title"] != ents[0].get("title"):
            errs.append("notes_title is not the newest CHANGELOG entry's title")
    return errs


# ------------------------------------------------------------------------------------------------ SideStore source
def read_ipa(path):
    """What a source must say about an .ipa, from its own Info.plist: SideStore refuses a file that differs."""
    try:
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", n)]
            if len(names) != 1:
                raise Problem(f"{path} does not hold exactly one app")
            info = plistlib.loads(z.read(names[0]))
        return {"bundle_id": info["CFBundleIdentifier"], "version": info["CFBundleShortVersionString"],
                "build": info["CFBundleVersion"], "min_os": info.get("MinimumOSVersion"),
                "privacy": {k: v for k, v in sorted(info.items()) if k.endswith("UsageDescription")}}
    except (zipfile.BadZipFile, OSError, KeyError, plistlib.InvalidFileException) as e:
        raise Problem(f"cannot read the app inside {path}: {e!r}")


def sidestore_source(a, latest, entry, ipa, old=None, repo=REPO):
    """The source SideStore and AltStore read (https://faq.altstore.io/developers/make-a-source), with this version
    first. No marketplaceID: that is for Apple-notarised apps, and SideStore refuses a source that has one."""
    s = a["sidestore"]
    if ipa["bundle_id"] != s["bundle_id"]:
        raise Problem(f"the .ipa is {ipa['bundle_id']}, not {s['bundle_id']}")
    if ipa["build"] != latest["version"]:
        raise Problem(f"the .ipa is build {ipa['build']}, not {latest['version']}")
    new = {"version": ipa["version"], "buildVersion": ipa["build"], "date": latest["date"],
           "localizedDescription": "\n".join(entry["notes"]) or entry["title"],
           "downloadURL": latest["url"], "size": latest["size"]}
    if ipa["min_os"]:
        new["minOSVersion"] = ipa["min_os"]
    try:
        kept = [v for v in old["apps"][0]["versions"] if v["buildVersion"] != new["buildVersion"]]
    except (TypeError, KeyError, IndexError):
        kept = []
    news = old.get("news", []) if isinstance(old, dict) else []  # tools/announce writes it; a release keeps it
    icon = f"https://raw.githubusercontent.com/{repo}/{BRANCH}/apps/{a['id']}/logo.png"
    return {"name": a["name"], "subtitle": s["subtitle"], "description": s["description"], "iconURL": icon,
            "website": s["website"], "tintColor": s["tint"],
            "apps": [{"name": a["name"], "bundleIdentifier": s["bundle_id"], "developerName": s["developer"],
                      "subtitle": s["subtitle"], "localizedDescription": s["description"], "iconURL": icon,
                      "tintColor": s["tint"], "category": "games", "versions": ([new] + kept)[:SIDESTORE_KEPT],
                      "appPermissions": {"entitlements": [], "privacy": ipa["privacy"]}}],
            "news": news}


def check_sidestore(doc, a, latest):
    try:
        app = doc["apps"][0]
        v = app["versions"][0]
        got = (app["bundleIdentifier"], v["buildVersion"], v["downloadURL"], v["size"])
    except (TypeError, KeyError, IndexError):
        return ["not a SideStore source"]
    want = (a["sidestore"]["bundle_id"], latest["version"], latest["url"], latest["size"])
    return [] if got == want else ["does not match latest.json"]


# ------------------------------------------------------------------------------------------------ READMEs
DOWNLOAD_FOR = {"apk": "Android", "exe": "Windows", "ipa": "iPhone and iPad"}


def download_label(a):
    """The words on an app's download link: app.json "download_label", or one that names the system."""
    if a.get("download_label"):
        return a["download_label"]
    return f"Download for {DOWNLOAD_FOR[a['ext']]} (.{a['ext']})" if a["ext"] in DOWNLOAD_FOR else f"Download .{a['ext']}"


def latest_line(a, l, changelog=None):
    """The "Latest" block of an app's page: the download first, in words a person can act on, then what is needed
    to check the file by hand."""
    if not l:
        return "**Latest:** nothing published here yet."
    n = version_name(changelog, l["version"])
    return (f"**Latest:** [Download {a['name']} {n or l['version']} (.{a['ext']})]({l['url']}) · {nice_date(l['date'])} · "
            f"{l['size'] / 1048576:.1f} MB · [What's new](CHANGELOG.md) · "
            f"[all releases](https://github.com/{REPO}/releases?q={a['id']}&expanded=true)\n\n"
            + (f"Build {l['version']}. " if n else "") + f"To check the download, its SHA-256 is `{l['sha256']}`")


def with_block(text, start, end, body):
    """text with the block between the two markers replaced (appended, markers and all, when absent)."""
    block = f"{start}\n{body}\n{end}"
    i, j = text.find(start), text.find(end)
    if i >= 0 and j > i:
        return text[:i] + block + text[j + len(end):]
    return text.rstrip("\n") + "\n\n" + block + "\n"


def app_readme(text, a, l, changelog=None):
    return with_block(text, LATEST_START, LATEST_END, latest_line(a, l, changelog))


def check_links(links, where):
    """[{label, url}] with https urls: the extra links an app's or project's row shows."""
    if not isinstance(links, list):
        return [f"{where} must be a list of {{label, url}}"]
    errs = []
    for x in links:
        if not (isinstance(x, dict) and isinstance(x.get("label"), str) and x["label"].strip()
                and isinstance(x.get("url"), str) and x["url"].startswith("https://")):
            errs.append(f"{where}: each link needs a label and an https url")
    return errs


def load_projects(root=ROOT):
    """docs/projects.json: public projects that are not self-updating apps (no releases here), listed in the same
    table. [] when the file is absent. Raises Problem when it is wrong."""
    p = os.path.join(root, "docs", "projects.json")
    if not os.path.exists(p):
        return []
    try:
        data = read_json(p)
    except (OSError, ValueError) as e:
        raise Problem(f"docs/projects.json is not JSON: {e}")
    errs, seen = [], set()
    if not isinstance(data, list):
        raise Problem("docs/projects.json must be a list")
    for i, x in enumerate(data):
        if not isinstance(x, dict):
            errs.append(f"entry {i} is not an object"); continue
        pid = x.get("id", f"#{i}")
        if not ID_RE.fullmatch(str(x.get("id", ""))) or x["id"] in seen:
            errs.append(f"{pid}: id must be a unique lower-case id")
        seen.add(x.get("id"))
        for k in ("name", "kind", "summary"):
            if not isinstance(x.get(k), str) or not x[k].strip():
                errs.append(f"{pid}: {k} must be a non-empty string")
        lg = x.get("logo")
        if lg is not None and not (isinstance(lg, str) and os.path.isfile(os.path.join(root, lg))):
            errs.append(f"{pid}: logo {lg!r} is not a file in the repo")
        errs += [f"{pid}: {e}" for e in check_links(x.get("links", []), "links")]
        if not x.get("links"):
            errs.append(f"{pid}: needs at least one link")
    if errs:
        raise Problem("docs/projects.json: " + "; ".join(errs))
    return data


def logo_path(app_id, root=ROOT):
    """apps/<id>/logo.png relative to the repo, or None when the app has no logo."""
    return f"apps/{app_id}/logo.png" if os.path.isfile(os.path.join(app_dir(app_id, root), "logo.png")) else None


def index_table(root=ROOT):
    """One table for the apps (with their latest build) and the public projects (with their links), as an HTML table:
    GitHub squeezes the logo of a Markdown table's narrow first column to a sliver, but honours a td width. Two
    columns only, the logo and everything else, so that on a phone the words and the download links keep the width:
    a third fixed column pushed them off the side of the screen. An app with "featured" in its app.json comes first."""
    esc = lambda s: html.escape(s, quote=False)
    rows = []

    def link(url, label, icon=None):
        """A link with its small icon in front (docs/images/icons/<icon>.svg, by default the one named after the label)."""
        icon = icon or label.lower()
        pic = (f'<img src="docs/images/icons/{icon}.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;'
               if os.path.isfile(os.path.join(root, "docs", "images", "icons", icon + ".svg")) else "")
        return f'<a href="{url}">{pic}{esc(label)}</a>'

    def row(img, name, kind, body):
        rows.append(f'<tr>\n<td width="{LOGO_PX}" align="center" valign="top">{img}</td>\n'
                    f'<td valign="top">{name}<br>{esc(kind)}<br><br>{body}</td>\n</tr>')

    apps, partners = [], {}
    for app_id in app_ids(root):
        try:
            a = load_app(app_id, root)
        except Problem:
            continue
        if a.get("superseded_by"):
            continue  # an old feed kept only so installed copies can still update; not listed
        if a.get("listed_with"):
            partners.setdefault(a["listed_with"], []).append(a)  # the same app for another system: one row for both
        else:
            apps.append((app_id, a))
    apps.sort(key=lambda x: (not x[1].get("featured"), x[0]))

    def read(app_id, name):
        p = os.path.join(app_dir(app_id, root), name)
        try:
            return read_json(p) if os.path.exists(p) else None
        except ValueError:
            return None

    def size(l):
        return f'{l["size"] / 1048576:.1f}&nbsp;MB'

    for app_id, a in apps:
        l = read(app_id, "latest.json")
        logo = logo_path(app_id, root)
        img = f'<a href="apps/{app_id}/README.md"><img src="{logo}" width="{LOGO_PX}" alt=""></a>' if logo else ""
        name = f'<b><a href="apps/{app_id}/README.md">{esc(a["name"])}</a></b>'
        if l:
            shown = version_name(read(app_id, "CHANGELOG.json"), l["version"]) or l["version"]
            many = a.get("download_links") or a.get("play_links") or partners.get(app_id)
            body = f'{esc(a["summary"])}<br><br><b>{esc(shown)}</b> · {esc(nice_date(l["date"]))}'
            # every download has a line of its own, then one line of the lesser links: nothing to hunt for on a phone
            body += f'<br>{link(l["url"], download_label(a), "download")} · {size(l)}'
            for x in a.get("download_links", []):
                body += f'<br>{link(x["url"], x["label"], "download")}' + (f' ({esc(x["note"])})' if x.get("note") else "")
            for b in partners.get(app_id, []):
                bl, label = read(b["id"], "latest.json"), download_label(b)
                body += "<br>" + (f'{link(bl["url"], label, "download")} · {size(bl)}' if bl else f"{esc(label)}: coming soon")
            for x in a.get("play_links", []):
                body += f'<br>{link(x["url"], x["label"], "play")}'
            body += "<br><br>" if many else "<br>"
            page = "CHANGELOG.md" if os.path.isfile(os.path.join(app_dir(app_id, root), "CHANGELOG.md")) else "CHANGELOG.json"
            body += link(f"apps/{app_id}/{page}", "What's new", "whats-new")
        else:
            body = f'{esc(a["summary"])}<br><br>not published yet'
        for x in a.get("links", []):
            body += f' · {link(x["url"], x["label"])}'
        row(img, name, a["platform"], body)
    for x in load_projects(root):
        img = f'<img src="{x["logo"]}" width="{LOGO_PX}" alt="">' if x.get("logo") else ""
        links = " · ".join(link(k["url"], k["label"]) for k in x["links"])
        row(img, f"<b>{esc(x['name'])}</b>", x["kind"], f"{esc(x['summary'])}<br><br>{links}")
    return "<table>\n<tbody>\n" + "\n".join(rows) + "\n</tbody>\n</table>"


def generated(app_id, root=ROOT):
    """{path in the repo: text} of the pages tools/publish writes for one listed app, from its files as they are now:
    the "Latest" block of its README (when it has one, or something is published) and CHANGELOG.md. {} for an old
    feed (superseded_by), whose pages are left alone."""
    a = load_app(app_id, root)
    if a.get("superseded_by"):
        return {}
    d, out = app_dir(app_id, root), {}
    try:
        cl = read_json(os.path.join(d, "CHANGELOG.json"))
    except (OSError, ValueError):
        return {}
    if check_changelog(cl, app_id):
        return {}
    lp, rp = os.path.join(d, "latest.json"), os.path.join(d, "README.md")
    l = read_json(lp) if os.path.exists(lp) else None
    if os.path.exists(rp):
        with open(rp, encoding="utf-8") as f:
            text = f.read()
        if l or LATEST_START in text:
            out[f"apps/{app_id}/README.md"] = app_readme(text, a, l, cl)
    out[f"apps/{app_id}/CHANGELOG.md"] = changelog_page(a, cl, row_mates(a, root))
    return out


def row_mates(a, root=ROOT):
    """The other apps in this app's row of the table: the same app for another system (app.json "listed_with")."""
    main = a.get("listed_with") or a["id"]
    out = []
    for other in app_ids(root):
        try:
            o = load_app(other, root)
        except Problem:
            continue
        if other != a["id"] and not o.get("superseded_by") and (other == main or o.get("listed_with") == main):
            out.append(o)
    return out


def root_readme(text, root=ROOT):
    return with_block(text, INDEX_START, INDEX_END, index_table(root))


# ------------------------------------------------------------------------------------------------ secret scan
# Names only ever leave this module with an offset: a match is never printed, logged or returned.
SECRET_PATTERNS = [
    ("private_key", rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"),
    ("github_token", rb"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b"),
    ("github_pat", rb"\bgithub_pat_[A-Za-z0-9_]{40,}"),
    ("tailscale_key", rb"\btskey-[a-z]+-[A-Za-z0-9]{6,}-[A-Za-z0-9]{10,}"),
    ("anthropic_key", rb"\bsk-ant-[A-Za-z0-9_-]{20,}"),
    ("openai_style_key", rb"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}"),
    ("aws_access_key", rb"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("slack_token", rb"\bxox[abposr]-[A-Za-z0-9-]{10,}"),
    ("google_api_key", rb"\bAIza[0-9A-Za-z_-]{35}\b"),
    ("jwt", rb"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    # a token has digits: Go's packed string tables put "Bearer " right before ordinary words ("Bearer UnknownEllipse...")
    ("bearer_token", rb"\b[Bb]earer (?=[A-Za-z._~+/-]{0,20}\d)[A-Za-z0-9._~+/-]{24,}=*"),
    ("password_assignment", rb"(?i)\b(?:password|passwd|pwd|secret|api_?key|access_?token|auth_?token)\s*[=:]\s*[\"']?(?![\"'%{$<(\[])[^\s\"'%{}$<>]{8,}"),
]
_COMPILED = [(n, re.compile(p)) for n, p in SECRET_PATTERNS]
_RUN_A = re.compile(rb"[\x20-\x7e\t]{6,}")
_RUN_W = re.compile(rb"(?:[\x20-\x7e\t]\x00){6,}")


def _runs(data):
    """(offset, bytes) of every printable run, as `strings -a` and `strings -a -e l` would find them."""
    for m in _RUN_A.finditer(data):
        yield m.start(), m.group()
    for m in _RUN_W.finditer(data):
        yield m.start(), m.group()[::2]


ALLOW_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scan-allow.json")


def load_allow(app_id):
    """{pattern name: {sha256 of an exact allowed match}} for one app, from tools/scan-allow.json. The file holds
    only hashes: {app-id: {pattern: [{"sha256": ..., "why": ...}]}}. Nothing else is ever waved through."""
    try:
        doc = read_json(ALLOW_FILE)
    except (OSError, ValueError):
        return {}
    out = {}
    for name, items in (doc.get(app_id) or {}).items():
        out[name] = {i["sha256"] for i in items if isinstance(i, dict) and SHA_RE.fullmatch(str(i.get("sha256", "")))}
    return out


def scan_bytes(data, where="", allow=None):
    hits = []
    for off, run in _runs(data):
        for name, rx in _COMPILED:
            for m in rx.finditer(run):
                if allow and hashlib.sha256(m.group()).hexdigest() in allow.get(name, ()):
                    continue
                hits.append((name, f"{where}{off + m.start()}"))
    return hits


def scan_file(path, app_id=None):
    """[(pattern name, offset)] for secret-shaped strings in a file. A zip (APK, JAR, ...) is also scanned member by
    member, decompressed, since its compressed bytes hide them. `strings` is what this does, in Python, so it needs
    nothing installed and the offsets are exact."""
    with open(path, "rb") as f:
        data = f.read()
    allow = load_allow(app_id) if app_id else None
    hits = scan_bytes(data, allow=allow)
    if data[:2] == b"PK":
        try:
            with zipfile.ZipFile(path) as z:
                for info in z.infolist():
                    if info.file_size > MAX_SIZE:
                        continue
                    hits += scan_bytes(z.read(info), f"{info.filename}:", allow)
        except (zipfile.BadZipFile, OSError, RuntimeError, NotImplementedError):
            pass
    return hits


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def today():
    return datetime.datetime.now().strftime("%Y-%m-%d")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def have(cmd):
    return shutil.which(cmd) is not None
