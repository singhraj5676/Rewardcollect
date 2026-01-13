from services.decision_service import calculate_xp

def test_xp_calculation_with_cap():
    policy = {
        "xp_per_rupee": 2,
        "persona_multipliers": {"NEW": 1.5},
        "max_xp_per_txn": 200
    }

    xp = calculate_xp(100, "NEW", policy)
    assert xp == 200  # capped
