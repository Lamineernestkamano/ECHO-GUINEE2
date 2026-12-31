def test_health_route_contract():
    # Test contract minimal; full integration tests will use an isolated test database.
    from app.api.routes.health import health_check

    assert health_check() == {"status": "ok", "service": "echo-guinee-api"}
