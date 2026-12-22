"""ADR 0010: StackLab runs without any AI model, inference engine or AI service."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Packages that load, run, train or call AI models. Content may teach about
# them; the application must not depend on them.
AI_PACKAGES = {
    "anthropic", "openai", "google-generativeai", "google-genai", "mistralai", "cohere", "ollama",
    "llama-cpp-python", "vllm", "transformers", "sentence-transformers", "huggingface-hub",
    "torch", "tensorflow", "jax", "onnxruntime", "keras", "langchain", "llama-index", "litellm",
}  # fmt: skip


def _name(req: str) -> str:
    return re.split(r"[\s<>=!~\[;]", req, maxsplit=1)[0].lower().replace("_", "-")


def test_no_ai_package_in_project_dependencies() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    reqs = list(project["project"].get("dependencies", []))
    for group in project.get("dependency-groups", {}).values():
        reqs += [r for r in group if isinstance(r, str)]
    assert {_name(r) for r in reqs} & AI_PACKAGES == set()


def test_no_ai_package_in_the_lock_file() -> None:
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    names = {p["name"].lower() for p in lock.get("package", [])}
    assert names & AI_PACKAGES == set()
