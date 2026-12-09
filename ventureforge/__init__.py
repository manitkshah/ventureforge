"""VentureForge: an AI agent that researches, vets and plans business ideas."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ventureforge")
except PackageNotFoundError:  # running from a source checkout without installing
    __version__ = "0.0.0+local"
