import numpy as np
import pandas as pd
import pytest

from analysis.identifiability_audit import audit_identifiability


def test_detects_exact_delay_flash_aliasing_within_and_between_subjects():
    frame = pd.DataFrame({
        "subject": ["A"] * 4 + ["B"] * 4,
        "n_flashes": [20, 30, 40, 50, 25, 35, 45, 55],
        "L_s": [2.5, 3.75, 5.0, 6.25, 3.125, 4.375, 5.625, 6.875],
    })
    report = audit_identifiability(frame)
    assert report["status"] == "PERFECT_LINEAR_ALIASING"
    assert report["affine_relation"]["intercept"] == pytest.approx(0.0)
    assert report["affine_relation"]["slope"] == pytest.approx(0.125)
    assert report["affine_relation"]["max_abs_residual"] == pytest.approx(0.0)
    assert report["design_identifiability"]["rank_of_[delay_flash_count]"] == 1
    assert report["design_identifiability"]["within_participant_predictor_rank"] == 1
    assert report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"] is False


def test_detects_affine_aliasing_with_nonzero_intercept():
    frame = pd.DataFrame({
        "subject": ["A"] * 3 + ["B"] * 3,
        "n_flashes": [20, 30, 40, 25, 35, 45],
        "L_s": [3.75, 5.0, 6.25, 4.375, 5.625, 6.875],
    })
    report = audit_identifiability(frame)
    assert report["status"] == "PERFECT_LINEAR_ALIASING"
    assert report["affine_relation"]["intercept"] == pytest.approx(1.25)
    assert report["affine_relation"]["slope"] == pytest.approx(0.125)
    # The two predictor columns alone can have rank 2 when the intercept is
    # nonzero; the full model matrix including its intercept is rank-deficient.
    assert report["design_identifiability"]["rank_of_[delay_flash_count]"] == 2
    assert report["design_identifiability"]["rank_of_[intercept_delay_flash_count]"] == 2
    assert report["design_identifiability"]["within_participant_predictor_rank"] == 1
    assert report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"] is False


def test_does_not_flag_non_collinear_data():
    frame = pd.DataFrame({
        "subject": ["A"] * 3 + ["B"] * 3,
        "n_flashes": [20, 30, 40, 20, 30, 40],
        "L_s": [2.0, 4.0, 4.5, 3.0, 3.5, 6.0],
    })
    report = audit_identifiability(frame)
    assert report["status"] == "NO_EXACT_LINEAR_ALIASING_DETECTED"
    assert report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"] is True


def test_rejects_missing_columns():
    with pytest.raises(ValueError, match="Missing required columns"):
        audit_identifiability(pd.DataFrame({"L_s": [1, 2]}))
