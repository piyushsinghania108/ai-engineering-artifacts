#!/usr/bin/env python3
"""
Feature Flags Module
====================
Simple YAML-based feature flag system with environment variable overrides.

Usage:
    from feature_flags import FeatureFlags

    flags = FeatureFlags.from_yaml("feature_flags.yaml")

    if flags.is_enabled("semantic_caching"):
        enable_cache()

    if flags.is_enabled("agent_mode"):
        run_agent()
"""

from __future__ import annotations

import os
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class Flag:
    """A single feature flag."""
    name: str
    enabled: bool
    description: str = ""
    rollout_percentage: int = 100
    allowed_environments: list[str] = field(default_factory=lambda: ["production", "staging", "development"])
    config: dict[str, Any] = field(default_factory=dict)
    owner: str = ""
    note: str = ""


class FeatureFlags:
    """Feature flag manager."""

    def __init__(self, flags: dict[str, Flag], environment: str = "production"):
        self._flags = flags
        self._environment = environment

    @classmethod
    def from_yaml(cls, filepath: str, environment: str | None = None) -> FeatureFlags:
        """Load feature flags from a YAML file."""
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"Feature flags file not found: {filepath}")

        with open(path) as f:
            data = yaml.safe_load(f)

        env = environment or data.get("global", {}).get("environment", "production")
        override_env = data.get("global", {}).get("override_env_vars", True)

        flags = {}
        for name, config in data.get("flags", {}).items():
            enabled = config.get("enabled", False)

            # Environment variable override
            if override_env:
                env_key = f"FEATURE_FLAG_{name.upper()}"
                env_val = os.getenv(env_key)
                if env_val is not None:
                    enabled = env_val.lower() in ("true", "1", "yes")

            flags[name] = Flag(
                name=name,
                enabled=enabled,
                description=config.get("description", ""),
                rollout_percentage=config.get("rollout_percentage", 100),
                allowed_environments=config.get("allowed_environments", ["production", "staging", "development"]),
                config=config.get("config", {}),
                owner=config.get("owner", ""),
                note=config.get("note", ""),
            )

        return cls(flags=flags, environment=env)

    def is_enabled(self, flag_name: str) -> bool:
        """Check if a feature flag is enabled."""
        flag = self._flags.get(flag_name)
        if flag is None:
            return False

        # Check environment
        if self._environment not in flag.allowed_environments:
            return False

        # Check enabled
        if not flag.enabled:
            return False

        # Check rollout percentage
        if flag.rollout_percentage < 100:
            return random.randint(1, 100) <= flag.rollout_percentage

        return True

    def get_config(self, flag_name: str) -> dict[str, Any]:
        """Get the configuration for a feature flag."""
        flag = self._flags.get(flag_name)
        if flag is None:
            return {}
        return flag.config

    def get_flag(self, flag_name: str) -> Flag | None:
        """Get the full flag object."""
        return self._flags.get(flag_name)

    def list_flags(self) -> list[dict[str, Any]]:
        """List all flags with their status."""
        return [
            {
                "name": flag.name,
                "enabled": flag.enabled,
                "effective": self.is_enabled(flag.name),
                "rollout": flag.rollout_percentage,
                "owner": flag.owner,
                "description": flag.description,
            }
            for flag in self._flags.values()
        ]

    def summary(self) -> str:
        """Print a summary of all flags."""
        lines = [
            f"Feature Flags ({self._environment})",
            "=" * 50,
        ]
        for flag in self._flags.values():
            effective = self.is_enabled(flag.name)
            icon = "✅" if effective else "❌"
            lines.append(f"  {icon} {flag.name:30s} rollout={flag.rollout_percentage}%")
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# Example
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    flags = FeatureFlags.from_yaml("feature_flags.yaml")
    print(flags.summary())
    print()
    print(f"Semantic caching: {flags.is_enabled('semantic_caching')}")
    print(f"Agent mode: {flags.is_enabled('agent_mode')}")
