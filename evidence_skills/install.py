"""Install one skill into a Codex project's .agents/skills directory."""
from argparse import ArgumentParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def install(name, project):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid Skill name")
    source = ROOT / "skills" / name / "SKILL.md"
    if not source.is_file():
        raise ValueError(f"Unknown Skill: {name}")
    root = project.resolve(strict=True)
    skills = root / ".agents" / "skills"
    if not skills.resolve().is_relative_to(root):
        raise ValueError("Project skill directory resolves outside the project")
    skills.mkdir(parents=True, exist_ok=True)
    target = skills / name
    target.mkdir()
    try:
        (target / source.name).write_bytes(source.read_bytes())
        (target / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    except OSError:
        for file in (target / source.name, target / "LICENSE"):
            file.unlink(missing_ok=True)
        target.rmdir()
        raise
    return target


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--project", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        print(install(args.name, args.project))
    except (ValueError, OSError) as error:
        parser.exit(1, f"Install failed: {error}\n")
