p = r'C:\Python\Lib\site-packages\weasyprint\text\ffi.py'
s = open(p, encoding='utf-8').read()
m = {
    "'libgobject-2.0-0.dll'": "'gobject-2.0-0.dll'",
    "'libpango-1.0-0.dll'": "'pango-1.0-0.dll'",
    "'libharfbuzz-0.dll'": "'harfbuzz.dll'",
    "'libharfbuzz-subset-0.dll'": "'harfbuzz-subset.dll'",
    "'libharfbuzz-vector-0.dll'": "'harfbuzz-vector.dll'",
    "'libfontconfig-1.dll'": "'fontconfig-1.dll'",
    "'libpangoft2-1.0-0.dll'": "'pangoft2-1.0-0.dll'",
}
for a, b in m.items():
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)