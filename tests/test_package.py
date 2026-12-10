from __future__ import annotations

import importlib.metadata

import mackerelsky as m


def test_version() -> None:
    assert importlib.metadata.version("mackerelsky") == m.__version__
