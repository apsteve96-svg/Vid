from africreator.runtime import _recommendations


def test_no_gpu_blocks_heavy_generation():
    report = {"gpu": {"available": False, "vram_free_gib": None},
              "disk": {"free_gib": 50}, "ffmpeg": {"available": True}}
    assert any("Aucun GPU" in item for item in _recommendations(report))


def test_low_disk_warns_before_model_download():
    report = {"gpu": {"available": True, "vram_free_gib": 12},
              "disk": {"free_gib": 5}, "ffmpeg": {"available": True}}
    assert any("Espace disque" in item for item in _recommendations(report))
