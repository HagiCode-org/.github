# Fonts used by build-sheets.py

## osifont-lgpl3fe.ttf

- Source: https://github.com/hikikomori82/osifont (file `osifont-lgpl3fe.ttf`, downloaded 2026-12-21).
- License: GNU LGPL version 3 with font exception. The font exception allows documents that embed the glyphs, such as the generated SVG sheets (lettering converted to outlines), to be distributed under any license.
- Use: ISO 3098 technical lettering for Latin and Cyrillic text on the profile sheets.
- Missing glyphs: the font has no Ё, ё, Э, э and no ⇄. The Russian strings in `sheet_strings.py` avoid those letters; `build-sheets.py` warns when a non-CJK locale needs a fallback glyph.

## CJK text

Chinese, Japanese and Korean text uses the system Noto Sans CJK variable font (`NotoSansCJK-VF.ttc`, SIL Open Font License 1.1). It is not copied into this repository; `build-sheets.py` finds it with `fc-match` or the `NOTO_CJK` environment variable.
