from camera import follow_camera


def test_follow_moves_toward_target():
    x, y = follow_camera(0, 0, 10, 0, 0.5)
    assert x > 0
