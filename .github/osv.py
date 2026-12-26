#!/usr/bin/env python3
"""Fail on a known vulnerability in a library the release APK carries. oss-kit owns this file.

Gradle says what is on the release classpath, api.osv.dev says what is known about it. No lockfile to keep and
no scanner to download. The osv-scanner workflow this replaces found no lockfile in these projects and so
checked nothing. Needs the JDK and Android SDK a build needs:  python3 .github/osv.py
"""
import json
import re
import subprocess
import sys
import urllib.request

# "+--- group:name:1.0 -> 1.2 (*)", "\--- group:name -> 1.2", "+--- group:name:{strictly 1.0} -> 1.0"
LINE = re.compile(r"[+\\]--- ([\w.-]+):([\w.-]+)(?::(\{[^}]*\}|[\w.+-]+))?(?: -> ([\w.+:-]+))?")


def classpath(tree: str) -> list[tuple[str, str]]:
    found = set()
    for group, name, declared, chosen in LINE.findall(tree):
        if ":" in chosen:  # substituted by another module
            group, name, chosen = chosen.split(":")
        version = chosen or declared
        if version and not version.startswith("{"):
            found.add((f"{group}:{name}", version))
    return sorted(found)


def main() -> int:
    tree = subprocess.run(
        ["./gradlew", "-q", "--console=plain", ":app:dependencies", "--configuration", "releaseRuntimeClasspath"],
        check=True, capture_output=True, text=True).stdout
    libs = classpath(tree)
    if not libs:
        print("no libraries found on releaseRuntimeClasspath; did Gradle's report change?\n" + tree)
        return 1
    bad = []
    for i in range(0, len(libs), 500):
        batch = libs[i:i + 500]
        body = {"queries": [{"package": {"ecosystem": "Maven", "name": n}, "version": v} for n, v in batch]}
        req = urllib.request.Request("https://api.osv.dev/v1/querybatch", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            results = json.load(r)["results"]
        if len(results) != len(batch):
            print("OSV answered for a different number of libraries than asked")
            return 1
        bad += [(n, v, [x["id"] for x in res["vulns"]]) for (n, v), res in zip(batch, results) if res.get("vulns")]
    for name, version, ids in bad:
        print(f"{name} {version}: " + " ".join(f"https://osv.dev/{i}" for i in ids))
    print(f"{len(libs)} libraries asked, {len(bad)} with known vulnerabilities")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
