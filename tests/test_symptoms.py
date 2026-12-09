def test_add_symptom(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Headache",
            "severity": 7
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["patient_id"] == "P101"
    assert data["symptom_description"] == "Headache"
    assert data["severity"] == 7
    assert data["timestamp"] is not None


def test_empty_patient_id(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "",
            "symptom_description": "Headache",
            "severity": 7
        }
    )

    assert response.status_code == 422


def test_empty_symptom(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "",
            "severity": 7
        }
    )

    assert response.status_code == 422


def test_invalid_severity_zero(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Headache",
            "severity": 0
        }
    )

    assert response.status_code == 422


def test_invalid_severity_eleven(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Headache",
            "severity": 11
        }
    )

    assert response.status_code == 422


def test_valid_severity_five(client):

    response = client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Cough",
            "severity": 5
        }
    )

    assert response.status_code == 200


def test_get_patient_symptoms(client):

    client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Headache",
            "severity": 7
        }
    )

    response = client.get("/patients/P101/symptoms")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["symptom_description"] == "Headache"


def test_unknown_patient(client):

    response = client.get("/patients/P999/symptoms")

    assert response.status_code == 200
    assert response.json() == []


def test_five_symptom_records(client):

    symptoms = [
        ("Headache", 7),
        ("Fever", 8),
        ("Cough", 5),
        ("Fatigue", 6),
        ("Headache", 4)
    ]

    for description, severity in symptoms:

        response = client.post(
            "/symptoms",
            json={
                "patient_id": "P101",
                "symptom_description": description,
                "severity": severity
            }
        )

        assert response.status_code == 200

    response = client.get("/patients/P101/symptoms")

    data = response.json()

    assert len(data) == 5

    assert len({record["id"] for record in data}) == 5


def test_patient_data_is_separated(client):

    client.post(
        "/symptoms",
        json={
            "patient_id": "P101",
            "symptom_description": "Headache",
            "severity": 7
        }
    )

    client.post(
        "/symptoms",
        json={
            "patient_id": "P102",
            "symptom_description": "Fever",
            "severity": 8
        }
    )

    response = client.get("/patients/P101/symptoms")

    data = response.json()

    assert len(data) == 1
    assert data[0]["patient_id"] == "P101"