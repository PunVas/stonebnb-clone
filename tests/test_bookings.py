import datetime

def test_create_and_get_listing(client):
    # Login
    client.post("/auth/signup", json={"email": "owner@example.com", "password": "pwd"})
    login_res = client.post("/auth/login", data={"username": "owner@example.com", "password": "pwd"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Listing
    response = client.post(
        "/listings",
        json={
            "title": "Test Apt",
            "description": "Nice place",
            "price": 100,
            "location": "NY",
            "guests": 2
        },
        headers=headers
    )
    assert response.status_code == 200
    return response.json()

def test_booking_conflict_logic(client):
    # Setup: Create Listing
    listing = test_create_and_get_listing(client)
    listing_id = listing["id"]
    
    # Login as User
    client.post("/auth/signup", json={"email": "user@example.com", "password": "pwd"})
    login_res = client.post("/auth/login", data={"username": "user@example.com", "password": "pwd"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Booking 1: Jan 1 to Jan 5
    res1 = client.post(
        "/bookings",
        json={"listing_id": listing_id, "start_date": "2023-01-01", "end_date": "2023-01-05"},
        headers=headers
    )
    assert res1.status_code == 200
    
    # Booking 2: Jan 3 to Jan 7 (Overlap!) -> Should Fail
    res2 = client.post(
        "/bookings",
        json={"listing_id": listing_id, "start_date": "2023-01-03", "end_date": "2023-01-07"},
        headers=headers
    )
    assert res2.status_code == 409
    
    # Booking 3: Jan 5 to Jan 8 (No Overlap, strict > logic?)
    # Logic is: Start < EndB AND End > StartB
    # Here: New(5, 8). Existing(1, 5).
    # 5 < 5 (False) -> No Overlap if logic is correct.
    # Note: Usually checkout date is not a stayed night.
    # My Logic: Start < E_End AND End > E_Start
    # 5 < 5 is False. So it allows it.
    res3 = client.post(
        "/bookings",
        json={"listing_id": listing_id, "start_date": "2023-01-05", "end_date": "2023-01-08"},
        headers=headers
    )
    assert res3.status_code == 200
