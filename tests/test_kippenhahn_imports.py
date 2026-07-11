def test_kippenhahn_modules_import_as_package():
    from stellar_rbef.kippenhahn import kipp_data, mesa_data
    from stellar_rbef.kippenhahn import diagram

    assert mesa_data is not None
    assert kipp_data is not None
    assert diagram is not None
