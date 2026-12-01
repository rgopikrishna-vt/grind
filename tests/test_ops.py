from app import create_app


def make_app(tmp_path, monkeypatch, **env):
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    return create_app({"TESTING": True, "SECRET_KEY": "test", "DATABASE": str(tmp_path / "t.sqlite3")})


def test_health_is_ok_and_skips_the_database(tmp_path, monkeypatch):
    app = make_app(tmp_path, monkeypatch)
    import app.auth as auth

    calls = []
    monkeypatch.setattr(auth, "get_db", lambda: calls.append(1))
    resp = app.test_client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}
    assert calls == []
    assert "Set-Cookie" not in resp.headers


def test_version_reports_baked_commit(tmp_path, monkeypatch):
    app = make_app(tmp_path, monkeypatch, GIT_COMMIT="abc123", BUILD_TIME="2026-12-01T00:00:00Z")
    data = app.test_client().get("/version").get_json()
    assert data["commit"] == "abc123"
    assert data["built_at"] == "2026-12-01T00:00:00Z"


def test_version_defaults_to_unknown(tmp_path, monkeypatch):
    monkeypatch.delenv("GIT_COMMIT", raising=False)
    app = make_app(tmp_path, monkeypatch)
    assert app.test_client().get("/version").get_json()["commit"] == "unknown"


def test_proxy_hops_trusts_forwarded_proto(tmp_path, monkeypatch):
    app = make_app(tmp_path, monkeypatch, PROXY_HOPS="1")

    @app.route("/_scheme")
    def scheme():
        from flask import request
        return request.scheme

    resp = app.test_client().get("/_scheme", headers={"X-Forwarded-Proto": "https"})
    assert resp.get_data(as_text=True) == "https"


def test_secure_cookie_flag_from_env(tmp_path, monkeypatch):
    assert make_app(tmp_path, monkeypatch, SESSION_COOKIE_SECURE="1").config["SESSION_COOKIE_SECURE"] is True
    monkeypatch.delenv("SESSION_COOKIE_SECURE")
    assert make_app(tmp_path, monkeypatch).config["SESSION_COOKIE_SECURE"] is False
