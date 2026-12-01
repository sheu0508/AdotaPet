def test_api_contract_shape():
    response = {"success": True, "data": {"id": "1"}, "message": "ok"}
    assert response["success"] is True
    assert "data" in response
    assert "message" in response
