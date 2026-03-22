def test_login_me_and_audit(client, admin_token, psychologist_token):
    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {psychologist_token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "psy@test.local"

    logs = client.get("/api/v1/audit", headers={"Authorization": f"Bearer {admin_token}"})
    assert logs.status_code == 200
    actions = [item["action"] for item in logs.json()]
    assert "create_psychologist" in actions
