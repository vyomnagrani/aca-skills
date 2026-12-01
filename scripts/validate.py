"""Validate the portable ACA catalog without network access or Azure credentials."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SEMVER = re.compile(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def local_path(base: Path, value: str, boundary: Path) -> Path:
    """Resolve a portable manifest/link path, rejecting escape from its package."""
    if "\\" in value or urlsplit(value).scheme or value.startswith("/"):
        raise ValueError(f"not a relative portable path: {value}")
    path = (base / unquote(urlsplit(value).path)).resolve()
    if not path.is_relative_to(boundary.resolve()):
        raise ValueError(f"path escapes package: {value}")
    return path


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors = []

    def problem(path: Path, message: str) -> None:
        errors.append(f"{path.relative_to(root).as_posix()}: {message}")

    def read_json(path: Path) -> dict:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("manifest must be an object")
            return data
        except (OSError, ValueError) as exc:
            problem(path, str(exc))
            return {}

    marketplace_path = root / ".github" / "plugin" / "marketplace.json"
    marketplace = read_json(marketplace_path)
    mirror_path = root / ".claude-plugin" / "marketplace.json"
    if read_json(mirror_path) != marketplace:
        problem(mirror_path, "marketplace mirrors differ")
    if marketplace.get("name") != "aca-skills":
        problem(marketplace_path, "marketplace name must be aca-skills")
    owner = marketplace.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        problem(marketplace_path, "owner.name is required")
    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or not entries:
        problem(marketplace_path, "plugins must be a nonempty array")
        return errors

    plugin_names = set()
    for entry in entries:
        if not isinstance(entry, dict):
            problem(marketplace_path, "each plugin entry must be an object")
            continue
        name, source = entry.get("name"), entry.get("source")
        if not isinstance(name, str) or not NAME.fullmatch(name):
            problem(marketplace_path, "invalid plugin name")
            continue
        if name in plugin_names:
            problem(marketplace_path, f"duplicate plugin: {name}")
        plugin_names.add(name)
        if not isinstance(source, str) or not source.startswith("./"):
            problem(marketplace_path, f"{name}: source must start with ./")
            continue
        try:
            plugin = local_path(root, source, root)
        except ValueError as exc:
            problem(marketplace_path, str(exc))
            continue
        manifest_path = plugin / "plugin.json"
        manifest = read_json(manifest_path)
        mirror_path = plugin / ".claude-plugin" / "plugin.json"
        if read_json(mirror_path) != manifest:
            problem(mirror_path, "plugin mirrors differ")
        if manifest.get("name") != name:
            problem(manifest_path, "name differs from marketplace entry")
        version = manifest.get("version")
        if not isinstance(version, str) or not SEMVER.fullmatch(version):
            problem(manifest_path, "version must be semantic version")
        if manifest.get("skills") != ["./skills/"]:
            problem(manifest_path, "skills must be ['./skills/']")
        if any(key in manifest for key in ("mcpServers", "hooks", "agents")):
            problem(manifest_path, "this catalog must remain skills-only")

        skills_root = plugin / "skills"
        if not skills_root.is_dir():
            problem(manifest_path, "skills directory missing")
            continue
        skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
        if not skill_dirs:
            problem(manifest_path, "no skills discovered")
        names = {path.name for path in skill_dirs}
        for directory in skill_dirs:
            path = directory / "SKILL.md"
            try:
                text = path.read_text(encoding="utf-8")
                match = re.match(r"\A---\n(.*?)\n---\n(.+)", text, re.DOTALL)
                if not match:
                    raise ValueError("missing YAML frontmatter or skill body")
                metadata = yaml.safe_load(match.group(1))
                if not isinstance(metadata, dict):
                    raise ValueError("frontmatter must be a mapping")
                if metadata.get("name") != directory.name:
                    raise ValueError("name must match directory")
                if not NAME.fullmatch(directory.name) or len(directory.name) > 64:
                    raise ValueError("invalid skill name")
                description = metadata.get("description")
                if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
                    raise ValueError("description must be a string of 1-1024 characters")
                if len(text.splitlines()) > 500:
                    raise ValueError("SKILL.md exceeds 500 lines; move detail to references")
                routed = set(re.findall(r"`(aca-[a-z0-9-]+)`", text))
                for missing in sorted(routed - names):
                    problem(path, f"unknown skill reference: {missing}")
                if directory.name == "aca-expert":
                    for missing in sorted(names - routed - {"aca-expert"}):
                        problem(path, f"router does not cover: {missing}")
            except (OSError, ValueError, yaml.YAMLError) as exc:
                problem(path, str(exc))

            reached = {path.resolve()}
            pending = [path]
            while pending:
                current = pending.pop()
                if not current.is_file():
                    continue
                for target in LINK.findall(current.read_text(encoding="utf-8")):
                    if urlsplit(target).scheme or target.startswith("#"):
                        continue
                    try:
                        linked = local_path(current.parent, target, directory)
                        if not linked.is_file():
                            raise ValueError(f"broken local link: {target}")
                        if linked not in reached:
                            reached.add(linked)
                            if linked.suffix == ".md":
                                pending.append(linked)
                    except ValueError as exc:
                        problem(current, str(exc))
            for reference in directory.glob("references/**/*.md"):
                if reference.resolve() not in reached:
                    problem(reference, "reference is not reachable from SKILL.md")

    for path in [root / "README.md", root / "CONTRIBUTING.md"]:
        if not path.is_file():
            problem(path, "required documentation missing")
            continue
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if urlsplit(target).scheme or target.startswith("#"):
                continue
            try:
                if not local_path(path.parent, target, root).is_file():
                    problem(path, f"broken local link: {target}")
            except ValueError as exc:
                problem(path, str(exc))
    return errors


if __name__ == "__main__":
    problems = validate(ROOT)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    count = len(list((ROOT / "plugins").glob("*/skills/*/SKILL.md")))
    print(f"OK: {count} skills; manifests, YAML, routing and reference links are valid.")
