def test_public_submission_filters_and_reports(client, psychologist_token, sample_test_payload):
    headers = {"Authorization": f"Bearer {psychologist_token}"}
    created = client.post("/api/v1/tests", json=sample_test_payload, headers=headers)
    assert created.status_code == 200, created.text
    test = created.json()
    test_id = test["id"]
    question_id = test["sections"][0]["questions"][0]["id"]

    link_resp = client.post(f"/api/v1/tests/{test_id}/links", json={"title": "Main link"}, headers=headers)
    assert link_resp.status_code == 200, link_resp.text
    token = link_resp.json()["token"]
    link_id = link_resp.json()["id"]

    public_test = client.get(f"/api/v1/public/links/{token}")
    assert public_test.status_code == 200

    submit = client.post(
        f"/api/v1/public/links/{token}/submit",
        json={
            "client": {
                "full_name": "Иван Иванов",
                "email": "ivan@example.com",
                "phone": "+79991112233",
                "extra_fields": {},
            },
            "answers": [{"question_id": question_id, "question_code": "q1", "value": {"value": "a"}}],
        },
    )
    assert submit.status_code == 200, submit.text
    submission_id = submit.json()["id"]
    assert submit.json()["metrics_snapshot"]["metric1"] == 2.0

    filtered = client.get(
        f"/api/v1/tests/{test_id}/submissions",
        params={"link_id": link_id, "full_name": "Иван", "email": "ivan@", "phone": "1122"},
        headers=headers,
    )
    assert filtered.status_code == 200, filtered.text
    assert len(filtered.json()) == 1

    html = client.get(f"/api/v1/reports/submissions/{submission_id}/client/html", headers=headers)
    assert html.status_code == 200
    assert "Иван Иванов" in html.text

    docx = client.get(f"/api/v1/reports/submissions/{submission_id}/psychologist/docx", headers=headers)
    assert docx.status_code == 200
    assert docx.headers["content-type"].startswith("application/vnd.openxmlformats-officedocument")
