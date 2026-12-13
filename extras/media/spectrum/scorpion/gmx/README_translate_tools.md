# GMX ROM text tools

These Python scripts help inspect and translate text in a Scorpion GMX ROM. Neither script needs an external Python package.

## `extractcirillic.py`

`extractcirillic.py` scans a binary file for printable text containing Cyrillic characters. It decodes the text as CP866 and prints each match with its hexadecimal file offset. Only runs of at least ten bytes are shown. It reads the supplied file and does not change it.

```sh
python3 extractcirillic.py profgmx6xx043.9226se.rom
```

This is an inspection aid: short strings and text stored in other formats may not appear in its output.

## `translate_gmx_rom.py`

`translate_gmx_rom.py` reads `profgmx6xx043.9226se.rom` and writes a separate `profgmx6xx043.9226se.en.rom` beside it:

```sh
python3 translate_gmx_rom.py
```

The source must be exactly 512 KiB. The script translates selected CP866 strings in the ROM's date and monitor dictionary regions. Each English replacement must fit in the original byte length; shorter replacements are padded with spaces. Before writing the output, the script checks that the ROM size and all NUL byte positions are unchanged, so the dictionary's terminator based indexing is preserved. It raises an error if an expected source string is missing or a replacement is too long.

The translation table is embedded in the script. It does not translate every text location in the ROM. Keep the original ROM as the input when regenerating the English copy; the script never edits that source file.
