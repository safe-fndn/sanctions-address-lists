"""Adapter-level errors distinguishing structural failure from a valid empty result."""

from __future__ import annotations


class SchemaError(Exception):
    """The retrieved dataset's structure doesn't match what the adapter expects."""


class EmptyResultError(Exception):
    """The dataset parsed to zero records (a valid source may still yield zero addresses)."""


class UpstreamUnavailableError(Exception):
    """The source answered, but not with the dataset (e.g. it now sits behind a login page).

    Treated like an outage: not retried within a run, flagged as transient so the
    last good data is carried forward until the source has been unavailable too long.
    """
