from pathlib import Path

import pytest

from africreator.engines.base import GenerationRequest
from africreator.engines.wan21 import Wan21Engine


def request(**overrides):
    values = {
        "prompt": "A realistic presenter speaking to camera",
        "output_dir": Path("outputs"),
        "model_id": "wan21-t2v-1.3b",
        "width": 832,
        "height": 480,
        "duration_seconds": 1.125,
    }
    values.update(overrides)
    return GenerationRequest(**values)


def test_wan_request_accepts_valid_smoke_profile():
    Wan21Engine().validate(request())


@pytest.mark.parametrize(
    "overrides",
    [
        {"prompt": " "},
        {"width": 831},
        {"height": 479},
        {"duration_seconds": 0},
        {"duration_seconds": 10.1},
    ],
)
def test_wan_request_rejects_invalid_values(overrides):
    with pytest.raises(ValueError):
        Wan21Engine().validate(request(**overrides))


def test_wan_engine_is_lazy():
    engine = Wan21Engine()
    assert engine._pipe is None
