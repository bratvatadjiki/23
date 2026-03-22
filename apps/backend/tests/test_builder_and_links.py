def test_builder_crud_and_links(client, psychologist_token, sample_test_payload):
    headers = {"Authorization": f"Bearer {psychologist_token}"}
    created = client.post("/api/v1/tests", json=sample_test_payload, headers=headers)
    assert created.status_code == 200, created.text
    test_id = created.json()["id"]

    section = client.post(
        f"/api/v1/tests/{test_id}/sections",
        json={"title": "Extra", "description": "x", "order_index": 10},
        headers=headers,
    )
    assert section.status_code == 200, section.text
    section_id = section.json()["id"]

    question = client.post(
        f"/api/v1/tests/{test_id}/sections/{section_id}/questions",
        json={
            "code": "q2",
            "type": "number",
            "title": "Сколько?",
            "description": "",
            "required": False,
            "order_index": 0,
            "settings": {},
            "options": [],
        },
        headers=headers,
    )
    assert question.status_code == 200, question.text
    question_id = question.json()["id"]

    option = client.post(
        f"/api/v1/tests/{test_id}/questions/{question_id}/options",
        json={"label": "Placeholder", "value": "ph", "score_value": 0, "order_index": 0},
        headers=headers,
    )
    assert option.status_code == 200, option.text
    option_id = option.json()["id"]

    upd_link = client.post(
        f"/api/v1/tests/{test_id}/links",
        json={"title": "School 234", "max_uses": 5},
        headers=headers,
    )
    assert upd_link.status_code == 200, upd_link.text
    link_id = upd_link.json()["id"]

    patch = client.patch(f"/api/v1/links/{link_id}", json={"title": "School 235"}, headers=headers)
    assert patch.status_code == 200
    assert patch.json()["title"] == "School 235"

    disabled = client.post(f"/api/v1/links/{link_id}/disable", headers=headers)
    assert disabled.status_code == 200
    assert disabled.json()["is_active"] is False

    enabled = client.post(f"/api/v1/links/{link_id}/enable", headers=headers)
    assert enabled.status_code == 200
    assert enabled.json()["is_active"] is True

    delete_option = client.delete(f"/api/v1/tests/{test_id}/options/{option_id}", headers=headers)
    assert delete_option.status_code == 200
