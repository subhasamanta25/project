import health_check

def test_service_up():
    assert health_check.is_service_up(200) == True

def test_service_down():
    assert health_check.is_service_up(500) == False

def is_service_up(status_code):
    return status_code == 200