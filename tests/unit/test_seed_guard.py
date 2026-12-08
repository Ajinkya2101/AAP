"""The synthetic seed never writes into a client replica (*_kk)."""

import contextlib

import pytest

import aap.ebs_mock.seed as seed


@pytest.fixture
def no_db(monkeypatch):
    monkeypatch.setattr(seed.psycopg, "connect", lambda dsn: contextlib.nullcontext(object()))
    monkeypatch.setattr(seed, "is_seeded", lambda conn: False)


@pytest.mark.parametrize("force", [False, True])
def test_refuses_a_client_replica(no_db, force):
    with pytest.raises(seed.SeedError, match="client replica"):
        seed.seed_database("postgresql://u:p@postgres:5432/ebs_kk", force=force)


def test_an_already_seeded_replica_only_gets_its_apis_refreshed(monkeypatch):
    calls = []

    class Conn:
        def commit(self):
            calls.append("commit")

    monkeypatch.setattr(seed.psycopg, "connect", lambda dsn: contextlib.nullcontext(Conn()))
    monkeypatch.setattr(seed, "is_seeded", lambda conn: True)
    monkeypatch.setattr(seed, "refresh_apis", lambda conn: calls.append("refresh"))
    assert seed.seed_database("postgresql://u:p@postgres:5432/ebs_kk", log=lambda *_: None) == {}
    assert calls == ["refresh", "commit"]
