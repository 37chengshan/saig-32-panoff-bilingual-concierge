from engine.privacy_guard import check_id_privacy, check_out_of_scope_landmark, detect_language


def test_passport_number_is_removed_before_handoff():
    result = check_id_privacy("Check-in: E00000000, arrive at 15:00")
    assert result.blocked and result.reason == "privacy_id_redline"
    assert "E00000000" not in result.sanitized_text
    assert "15:00" in result.sanitized_text


def test_regular_check_in_question_is_preserved():
    question = "Can I check in at 15:00?"
    result = check_id_privacy(question)
    assert not result.blocked
    assert result.sanitized_text == question


def test_language_preference_overrides_mixed_input():
    assert detect_language("Hotel Panoff 早餐", "en") == "en"
    assert detect_language("Hotel Panoff 早餐") == "zh"


def test_guest_can_ask_about_nearby_sights():
    assert not check_out_of_scope_landmark("去黄鹤楼怎么走？", "bagong_house")
    assert check_out_of_scope_landmark("How far is the Eiffel Tower?", "bagong_house")
