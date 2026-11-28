# Compatibility verification

## StartAllBack 3.9.29.5433 x64

The 1.0.4 executable hash check rejected this update and disabled all overlays.
The updated allowlist retains 3.9.28.5423 and adds the verified 3.9.29.5433 executable:

`c57ecd70bd8982b037397c2f6f0d527495032013ed94504963f69d12541bbe4f`

Static inspection on 2026-11-28 confirmed:

- `TSettingsListItem` VMT at 0x5b9750 still reports size 0xa0 and the same class name.
- Disassembly at 0x5bbbd4–0x5bbd47 (92 instructions, checkbox and option keyboard handling), 0x5bc4cb–0x5bc6b8 (110 instructions, state drawing), and 0x5bd83a–0x5bd87d (19 instructions, setting persistence) is identical to the retained 3.9.28 inspection.
- All saved DFM resources are byte-identical except TFRMTRAY. Its sole change is the Seconds menu caption resource reference, from `@timedate.cpl,-1189` to `@powrprof.dll,-80`. The 14 combo boxes and their identifying structure are unchanged.
- Unknown executable hashes remain disabled; object class, size, options and read bounds continue to be validated.

NVDA 2026.3 release source and Developer Guide were reviewed for AppModule overlays, termination, core.callLater, state/value events and native list item structures. The installed NVDA reports 2026.3.1 AMD64. On 2026-11-28, the user confirmed that state speech was restored after reloading. Braille output has not been independently confirmed.
