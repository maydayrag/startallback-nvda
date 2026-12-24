# Compatibility verification

## StartAllBack 3.9.30.5441 x64

On 2026-12-24, an installation labelled 1.0.5 still contained both Python modules from 1.0.4. NVDA logged that the executable check had disabled the enhancements. The user confirmed that speech returned on NVDA 2026.3.3 after restoring the published 1.0.5 modules. Version 1.0.6 ships those same modules and adds a build check for the obsolete restriction.

The settings item class and size, all 12 form resources, and the inspected keyboard, drawing and persistence code match 3.9.29.5433. The user confirmed speech recovery, without a separate test of every control or braille output.

## StartAllBack 3.9.29.5433 x64

The 1.0.4 executable hash check rejected this update and disabled all overlays.
The verified 3.9.29.5433 executable has this hash (recorded as evidence, not used as a runtime allowlist):

`c57ecd70bd8982b037397c2f6f0d527495032013ed94504963f69d12541bbe4f`

Static inspection on 2026-11-28 confirmed:

- `TSettingsListItem` VMT at 0x5b9750 still reports size 0xa0 and the same class name.
- Disassembly at 0x5bbbd4–0x5bbd47 (92 instructions, checkbox and option keyboard handling), 0x5bc4cb–0x5bc6b8 (110 instructions, state drawing), and 0x5bd83a–0x5bd87d (19 instructions, setting persistence) is identical to the retained 3.9.28 inspection.
- All saved DFM resources are byte-identical except TFRMTRAY. Its sole change is the Seconds menu caption resource reference, from `@timedate.cpl,-1189` to `@powrprof.dll,-80`. The 14 combo boxes and their identifying structure are unchanged.
- Version 1.0.5 no longer gates enhancements on an executable hash. Compatible updates can reuse the same add-on. Object class, size, options and read bounds continue to be validated per item; unrecognized items retain native NVDA behavior without disabling other items. Combo box labels continue to require the recognized page and control structure.

These checks detect known structural mismatches but cannot guarantee compatibility with all future internal changes. New controls or incompatible layouts may require an add-on update.

NVDA 2026.3 release source and Developer Guide were reviewed for AppModule overlays, termination, core.callLater, state/value events and native list item structures. The installed NVDA reports 2026.3.1 AMD64. On 2026-11-28, the user confirmed that state speech was restored after reloading. Braille output has not been independently confirmed.
