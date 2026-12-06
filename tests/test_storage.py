"""Automated tests for storage.py: damaged files are kept, not overwritten.

The tests use a temporary folder, so the real products.json
and sales.json are not touched.
"""
import tempfile
from pathlib import Path

import storage

with tempfile.TemporaryDirectory() as folder:
    storage.SALES_FILE = Path(folder) / "sales.json"
    storage.PRODUCTS_FILE = Path(folder) / "products.json"
    sales_backup = Path(str(storage.SALES_FILE) + ".bak")
    products_backup = Path(str(storage.PRODUCTS_FILE) + ".bak")

    # Given: no sales file, then an empty list is expected
    assert storage.load_sales() == []

    # Given: saved sales, then they are loaded again unchanged
    storage.save_sales([{"invoice_number": 1}])
    assert storage.load_sales() == [{"invoice_number": 1}]
    # No temporary file is left behind
    assert not Path(str(storage.SALES_FILE) + ".tmp").exists()

    # Given: a damaged sales file (closing bracket missing)
    storage.SALES_FILE.write_text('[{"invoice_number": 1}', encoding="utf-8")
    # Then: the program starts empty, but the old text is kept as .bak
    assert storage.load_sales() == []
    assert sales_backup.exists()
    assert "invoice_number" in sales_backup.read_text(encoding="utf-8")
    assert not storage.SALES_FILE.exists()

    # Given: a valid JSON file with the wrong structure (list, not dict)
    storage.PRODUCTS_FILE.write_text("[1, 2]", encoding="utf-8")
    # Then: default products are used and the old file is kept
    assert storage.load_products() == storage.default_data()
    assert products_backup.exists()

print("All tests passed.")
