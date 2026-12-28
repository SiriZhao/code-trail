"""Verify the four approved release assets against this public commit. No source access."""

import argparse
import json
import re
import stat
import tarfile
import time
import zlib
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

BASE = "https://sirizhao.github.io/code-trail/"
RELEASES = "https://github.com/SiriZhao/code-trail/releases/download/"
VERSION = re.compile(r"\d+\.\d+\.\d+(?:-rc\.[1-9]\d*)?")
# Each public guide has two translations, one local preview per language and
# only the screenshots listed here. This is a set of names, not a directory grant.
GUIDES = (
    "c choose cpp debugging dsa exam first-program java javascript mobile "
    "python review sql teach terms web week"
).split()
SUBJECTS = (
    "bash c clojure cobol cpp csharp css d dart dsa elixir erlang fortran fsharp "
    "go groovy haskell html java javascript julia kotlin lisp lua nim objc ocaml "
    "octave pascal perl php python r ruby rust scala sql swift typescript vb zig"
).split()
SCREENSHOTS = (
    "c-mistake c-problem c-solved c-sum check course-hi course-original cpp-join "
    "css-lab-campus-stripes graded hello html-lab-journal javascript-join mistakes "
    "mobile-backup mobile-c-editor mobile-c-mistake mobile-py-run mobile-py-solved "
    "orig-hello-world py-examples py-run py-solved py-split python-join sql-roster "
    "steps timer week"
).split()
GUIDE_FILES = {"guides/guide.css"}
for lang, folder in (("zh", "guides/"), ("en", "guides/en/")):
    GUIDE_FILES.add("guides/first-lab-" + lang + ".pdf")
    GUIDE_FILES.add(folder + "index.html")
    GUIDE_FILES.update(folder + k + "/index.html" for k in GUIDES)
    for stem, keys, ext in (
        ("images/", SCREENSHOTS, ".webp"),
        ("share/course-", SUBJECTS, ".png"),
        ("share/guide-", ["index", *GUIDES], ".png"),
    ):
        GUIDE_FILES.update("guides/" + stem + k + "-" + lang + ext for k in keys)
PATH = re.compile(
    r"assets/(?:(?:c|e|w|Info|esm)-[A-Za-z0-9_-]{8}\.js|r-[A-Za-z0-9_-]{8}\.css)|"
    r"learn/(?:(?:en/)?(?:[a-z]+/)?index\.html|page\.(?:js|css))|"
    r"sandrun/(?:cc\.wasm|runtime\.wasm|XCC-LICENSE)|"
    r"engines/0\.10\.3-v2/(?:clang-fs|clang|wasm-ld|python-3\.11\.3|ruby-3\.2\.0|"
    r"wasmedge_quickjs|sqlite|php-cgi-8\.2\.0)\.(?:wasm|pack)\.data|"
    r"worksheets/(?:en|zh)\.pdf|(?:icon|notebook|summit)\.svg|preview(?:-en)?\.png|"
    r"index\.html|\.nojekyll|THIRD_PARTY\.txt|LICENSE|sitemap\.xml|release\.json"
)


def require(condition):
    if not condition:
        raise SystemExit("Distribution verification failed")


def digest(data):
    return sha256(data).hexdigest()


def identity(folder, tag):
    data = json.loads((folder / "distribution.json").read_bytes())
    version = data["version"]
    require(
        VERSION.fullmatch(version)
        and tag == "v" + version
        and set(data) == {"version", "profile", "assets"}
        and data["profile"] == "ct-static-v1"
    )
    expected = {
        f"code-trail-{tag}-{suffix}"
        for suffix in ("pages.zip", "pages.json", "exams-en.zip", "exams-zh.zip")
    }
    hashes = data["assets"]
    require(
        set(hashes) == expected
        and all(re.fullmatch("[a-f0-9]{64}", v) for v in hashes.values())
    )
    require(
        (folder / "SHA256SUMS").read_text()
        == "".join(hashes[k] + "  " + k + "\n" for k in sorted(hashes))
    )
    return hashes


def verify(folder, tag, assets, target):
    hashes = identity(folder, tag)
    require({p.name for p in assets.iterdir()} == set(hashes))
    for name, value in hashes.items():
        p = assets / name
        require(
            p.is_file()
            and not p.is_symlink()
            and p.stat().st_size <= 64000000
            and digest(p.read_bytes()) == value
        )
    prefix = f"code-trail-{tag}-pages"
    manifest = json.loads((assets / (prefix + ".json")).read_bytes())
    archive = assets / (prefix + ".zip")
    files = manifest["files"]
    require(
        manifest
        == {
            "version": tag[1:],
            "name": archive.name,
            "profile": "ct-static-v1",
            "base": "/code-trail/",
            "target": "github-pages",
            "bytes": archive.stat().st_size,
            "sha256": hashes[archive.name],
            "files": files,
        }
    )
    require(
        {
            "index.html",
            "release.json",
            "LICENSE",
            "THIRD_PARTY.txt",
            ".nojekyll",
            "sitemap.xml",
            "worksheets/en.pdf",
            "worksheets/zh.pdf",
            "sandrun/XCC-LICENSE",
        }
        <= files.keys()
    )
    if tag != "v2.2.0-rc.1":
        require(len(GUIDE_FILES) == 215 and GUIDE_FILES <= files.keys())
    else:
        require(not (GUIDE_FILES & files.keys()))
    require(not target.exists())
    with ZipFile(archive) as z:
        require(
            z.namelist() == sorted(files)
            and len(files) < 2000
            and sum(m.file_size for m in z.infolist()) < 310000000
        )
        for m in z.infolist():
            name = m.filename
            require(
                (name in GUIDE_FILES or PATH.fullmatch(name))
                and m.orig_filename == name
                and m.file_size <= 64000000
                and stat.S_IFMT(m.external_attr >> 16) == stat.S_IFREG
                and m.date_time == (1980, 1, 1, 0, 0, 0)
            )
            content = z.read(m)
            require(digest(content) == files[name])
            if name == "release.json":
                require(
                    json.loads(content)
                    == {
                        "version": tag[1:],
                        "profile": "ct-static-v1",
                        "base": "/code-trail/",
                    }
                )
            if name == "THIRD_PARTY.txt" or name == "LICENSE":
                require(content == (folder / name).read_bytes())
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(content)
    return files


PUBLIC = {
    ".github/workflows/pages.yml",
    "README.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "THIRD_PARTY.txt",
    "verify.py",
    "distribution.json",
    "SHA256SUMS",
}


def check_archive(folder, data, kind):
    """Compare GitHub source snapshots without extracting or running their contents."""
    require(len(data) <= 2000000)
    prefixes = set()
    seen = set()

    def compare(name, is_dir, raw):
        top, slash, path = name.partition("/")
        require(slash and re.fullmatch(r"code-trail-[A-Za-z0-9_.-]+", top))
        prefixes.add(top)
        if is_dir:
            require(path.rstrip("/") in {"", ".github", ".github/workflows"})
            return
        require(
            path in PUBLIC and path not in seen and raw == (folder / path).read_bytes()
        )
        seen.add(path)

    if kind == "zip":
        with ZipFile(BytesIO(data)) as z:
            require(len(z.infolist()) <= 12)
            for item in z.infolist():
                require(
                    item.filename == item.orig_filename
                    and item.file_size <= 500000
                    and stat.S_IFMT(item.external_attr >> 16)
                    in (0, stat.S_IFREG, stat.S_IFDIR)
                    and not item.flag_bits & 1
                )
                compare(item.filename, item.is_dir(), z.read(item))
    else:
        require(kind == "tar.gz")
        decoder = zlib.decompressobj(31)
        raw = decoder.decompress(data, 3000001)
        require(decoder.eof and not decoder.unused_data and len(raw) <= 3000000)
        with tarfile.open(fileobj=BytesIO(raw), mode="r:") as tar:
            for index, item in enumerate(tar):
                require(index < 12 and 0 <= item.size <= 500000)
                if item.isdir():
                    compare(item.name + "/", True, b"")
                else:
                    require(item.isfile() and not item.issparse())
                    compare(item.name, False, tar.extractfile(item).read(500001))
    require(seen == PUBLIC and len(prefixes) == 1)


def public_archives(folder, tag):
    identity(folder, tag)
    for kind in ("zip", "tar.gz"):
        url = f"https://github.com/SiriZhao/code-trail/archive/refs/tags/{tag}.{kind}"
        for attempt in range(4):
            try:
                with urlopen(url, timeout=30) as response:
                    require(response.status == 200)
                    check_archive(folder, response.read(2000001), kind)
                break
            except OSError:
                if attempt == 3:
                    raise SystemExit("Public source archive unavailable") from None
                time.sleep(2**attempt)
    print("Both public source archives match the eight approved files")


# One-time safety net for the first transition. A legacy release tag is not the deployed tree.
LEGACY = "legacy-pages-50594243182"
MANIFEST = "25100417ea87ae005150ac03c0a3ddec22ca5e834665d85ed9a8c5bf63e7ba8f"


def legacy_inventory(tag, approved, payload):
    import base64

    require(tag == LEGACY and approved == MANIFEST and len(payload) == 60192)
    raw = base64.b64decode(payload, validate=True)
    require(digest(raw) == MANIFEST)
    files = json.loads(raw)["files"]
    require(len(files) == 428)
    return files


def verify_snapshot(target, files):
    require(target.is_dir() and not target.is_symlink())
    dirs = {parent for name in files for parent in Path(name).parents}
    found = set()
    for path in target.rglob("*"):
        require(not path.is_symlink() and not path.is_junction())
        relative = path.relative_to(target)
        if path.is_dir():
            require(relative in dirs)
        else:
            name = relative.as_posix()
            require(path.is_file() and name in files and path.stat().st_size < 64000000)
            require(digest(path.read_bytes()) == files[name])
            found.add(name)
    require(found == set(files))


def capture(target, files):
    from concurrent.futures import ThreadPoolExecutor

    def fetch(name):
        url = BASE + name
        for attempt in range(3):
            try:
                with urlopen(url, timeout=40) as response:
                    require(response.status == 200 and response.geturl() == url)
                    data = response.read(64000001)
                    require(len(data) <= 64000000 and digest(data) == files[name])
                break
            except OSError:
                if attempt == 2:
                    raise SystemExit("Snapshot unavailable") from None
                time.sleep(2**attempt)
        path = target / name
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open("xb") as stream:
            stream.write(data)

    target.mkdir(exist_ok=False)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(fetch, files))
    verify_snapshot(target, files)


def check_site(files, extra):
    from concurrent.futures import ThreadPoolExecutor
    from urllib.error import HTTPError

    def check(entry):
        url, expected = entry
        for attempt in range(4):
            try:
                with urlopen(url, timeout=30) as response:
                    if (
                        expected
                        and response.status == 200
                        and digest(response.read(64000001)) == expected
                    ):
                        return True
            except HTTPError as e:
                if not expected and e.code == 404:
                    return True
            except OSError:
                pass
            time.sleep(2**attempt)
        return False

    jobs = [(BASE + k, v) for k, v in files.items()]
    jobs.extend(
        (BASE + k[:-10], v) for k, v in files.items() if k.endswith("index.html")
    )
    jobs.extend(extra)
    jobs.extend(
        (BASE + k, None)
        for k in (
            "src/main.tsx",
            "src/data/questions.json",
            "tools/catalog.mjs",
            "package-lock.json",
            "security/content-policy.json",
            ".git/HEAD",
            "vite.config.ts",
            next(n for n in files if n.endswith(".js")) + ".map",
        )
    )
    with ThreadPoolExecutor(max_workers=5) as pool:
        require(all(pool.map(check, jobs)))
    return len(jobs)


def live(folder, tag, assets):
    public_archives(folder, tag)
    hashes = identity(folder, tag)
    files = json.loads((assets / f"code-trail-{tag}-pages.json").read_bytes())["files"]
    check_site(files, [(RELEASES + tag + "/" + k, v) for k, v in hashes.items()])
    print("Public deployment and release assets verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("tag")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--check-archives", action="store_true")
    parser.add_argument("--first", choices=["capture", "check", "live"])
    args = parser.parse_args()
    if args.first:
        import os

        require(not args.live and not args.check_archives)
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
        spec = event["inputs"]
        require(
            spec["tag"] == args.tag
            and spec["digest"] == os.environ["EXPECTED"]
            and spec["operation"]
            in {
                "capture": {"capture"},
                "check": {"capture", "check", "restore"},
                "live": {"restore"},
            }[args.first]
        )
        files = legacy_inventory(args.tag, spec["digest"], spec["inventory"])
        if args.first == "capture":
            capture(Path("site"), files)
        elif args.first == "check":
            verify_snapshot(Path("site"), files)
        else:
            checks = check_site(files, [(BASE + "release.json", None)])
            require(checks == 522)
        print(args.first, len(files), "known legacy files verified")
    elif args.live:
        live(Path("."), args.tag, Path("downloads"))
    else:
        result = verify(Path("."), args.tag, Path("downloads"), Path("site"))
        print(len(result), "files verified")
        if args.check_archives:
            public_archives(Path("."), args.tag)
