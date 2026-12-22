"""Checks every Ruvelo package's runtime dependencies against standard/dependencies.json.

Run by .github/workflows/dependencies.yml every week; locally: python3 standard/check_dependencies.py
"""

import fnmatch
import json
import os
import sys
import urllib.request

ORG = "Ruvelo"
SKIP = {".github", "ruvelo.github.io"}
HERE = os.path.dirname(os.path.abspath(__file__))


def get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "ruvelo-standard"}
    if os.environ.get("GITHUB_TOKEN") and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def allowed(name, patterns):
    return any(fnmatch.fnmatch(name, pattern) for pattern in patterns)


def main():
    rules = json.load(open(os.path.join(HERE, "dependencies.json")))
    repos = get(f"https://api.github.com/orgs/{ORG}/repos?per_page=100&type=public")
    problems = []

    for repo in sorted(repos, key=lambda r: r["name"]):
        if repo["fork"] or repo["archived"] or repo["name"] in SKIP:
            continue
        try:
            composer = get(f"https://raw.githubusercontent.com/{ORG}/{repo['name']}/{repo['default_branch']}/composer.json")
        except Exception:
            continue  # no composer.json: nothing to check

        patterns = list(rules["everywhere"])
        for package, extra in rules["packages"].items():
            if fnmatch.fnmatch(repo["name"], package):
                patterns += list(extra)

        extra = [name for name in composer.get("require", {}) if not allowed(name, patterns)]
        if extra:
            problems.append((repo["name"], extra))

    lines = []
    if problems:
        lines.append("## New runtime dependencies\n")
        lines.append("Each one needs an entry, with its reason, in `standard/dependencies.json`, or to go.\n")
        lines += [f"- **{name}**: " + ", ".join(f"`{d}`" for d in deps) for name, deps in problems]
    else:
        lines.append("Every package requires only what `standard/dependencies.json` allows.")

    report = "\n".join(lines)
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
            summary.write(report + "\n")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
