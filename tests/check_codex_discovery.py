"""Check project-scoped discovery in an isolated Codex app-server process."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


SKILL = Path(__file__).resolve().parents[1] / "skills" / "humanwrite"


def send(server, message):
    server.stdin.write(json.dumps(message) + "\n")
    server.stdin.flush()


def response(server, request_id):
    for line in server.stdout:
        message = json.loads(line)
        if message.get("id") == request_id:
            if "error" in message:
                raise RuntimeError(message["error"])
            return message["result"]
    raise RuntimeError(f"No response for request {request_id}")


def main():
    with tempfile.TemporaryDirectory(prefix="humanwrite-install-") as directory:
        root = Path(directory).resolve()
        project = root / "project"
        home = root / "home"
        codex_home = root / "codex"
        home.mkdir()
        codex_home.mkdir()
        target = project / ".agents" / "skills" / SKILL.name
        shutil.copytree(SKILL, target)
        environment = {
            "HOME": str(home),
            "CODEX_HOME": str(codex_home),
            "PATH": os.environ["PATH"],
        }
        with subprocess.Popen(
            ["codex", "app-server", "--listen", "stdio://"],
            cwd=project,
            env=environment,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
        ) as server:
            try:
                send(server, {
                    "id": 0,
                    "method": "initialize",
                    "params": {"clientInfo": {"name": "humanwrite-test", "version": "0.1.0"}},
                })
                response(server, 0)
                send(server, {"method": "initialized"})
                send(server, {
                    "id": 1,
                    "method": "skills/list",
                    "params": {"cwds": [str(project)], "forceReload": True},
                })
                result, = response(server, 1)["data"]
                skill, = (skill for skill in result["skills"] if skill["name"] == SKILL.name)
                if result["errors"] or Path(skill["path"]) != target / "SKILL.md":
                    raise RuntimeError(f"Unexpected discovery result: {result}")
                print("Codex discovered HumanWrite from .agents/skills/humanwrite")
            finally:
                server.terminate()
                server.wait(timeout=5)


if __name__ == "__main__":
    main()
