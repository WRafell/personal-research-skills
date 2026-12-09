"""Callable experiment implementation, independent of CLI orchestration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ExperimentSettings:
    """Resolved settings supplied by a caller."""

    seed: int


@dataclass(frozen=True)
class ExperimentResults:
    """Structured output of the placeholder experiment."""

    seed: int


def run(settings: ExperimentSettings) -> ExperimentResults:
    """Return the placeholder result; replace with the scientific implementation."""
    return ExperimentResults(seed=settings.seed)
