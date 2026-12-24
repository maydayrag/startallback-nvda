"""將明確列出的使用者版檔案封裝成 NVDA 附加元件，並驗證最終成品。"""
import ast
from pathlib import Path
import zipfile

root = Path(__file__).resolve().parent
names = ("manifest.ini", "appModules/startallbackcfg.py", "appModules/startallbackState.py", "doc/zh_TW/readme.html", "doc/en/readme.html")
files = {name: (root / "addon" / name).read_bytes() for name in names}
for name, data in files.items():
    if name.endswith(".py"):
        ast.parse(data.decode("utf-8"))
module = files["appModules/startallbackcfg.py"].decode("utf-8")
assert all(item not in module for item in ("script_captureList", "captureControlTree", "NVDA+shift+f12"))
# 若誤放了舊版程式，停止封裝，避免更新 StartAllBack 後整個外掛又被停用。
if any(b"SUPPORTED_SHA256" in data or b"SUPPORTED_HASHES" in data for data in files.values()):
    raise ValueError("Obsolete StartAllBack executable restriction found")
archive = root / "StartAllBack-1.0.6.zip"
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
    for name, data in files.items():
        package.writestr(name, data)
with zipfile.ZipFile(archive) as package:
    assert package.testzip() is None
    assert set(package.namelist()) == set(files)
output = archive.with_suffix(".nvda-addon")
archive.replace(output)
assert output.read_bytes()[:4] == b"PK\x03\x04"
with zipfile.ZipFile(output) as package:
    assert package.testzip() is None
    assert set(package.namelist()) == set(files)
    assert 'version = "1.0.6"' in package.read("manifest.ini").decode("utf-8")
    assert 'name = "startallback"' in package.read("manifest.ini").decode("utf-8")
    for name, data in files.items():
        assert package.read(name) == data
print(f"Verified {output}")
