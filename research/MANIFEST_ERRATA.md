# Manifest Errata — Order 6.7B

Historical values below are preserved exactly. No historical manifest was rewritten.

## Stale historical freeze records

Independent comparison of `research/RESEARCH_FREEZE_ORDER_6_SHA256.txt` against the available files found 49 entries checked and exactly three stale records:

| Manifest | Path | Recorded hash | Available file | Actual hash | Status | Explanation |
|---|---|---|---|---|---|---|
| `research/RESEARCH_FREEZE_ORDER_6_SHA256.txt` | `research/ARTIFACT_INDEX.md` | `85b0e8cec4ddea9b4e23ee60f57b6ec87c9a78fdde328ee56838a926544061ba` | present | `d832f9c6edaa262947355a3dc8f2a892ad52e938ad5e4d976db649d7d4872c1d` | STALE_HISTORICAL_RECORD | The file changed after the older freeze manifest was generated; this is not a missing-file condition. |
| same | `research/MANUS_SESSION_ARCHIVE.md` | `bcaeeae0532c8a5f9d80c32a0aa4cf776db84feefcf79e1cc6f54f41912d9dd6` | present | `a41de70d99e35d7c3ee48f02db67243a7f9dec88c1992cef605c94bb23e4c744` | STALE_HISTORICAL_RECORD | Later archive metadata/content was added; the historical recorded value is retained. |
| same | `research/NEW_MANUS_SESSION_BOOTSTRAP.md` | `17b42ef4ff15c0b9303541497743f32e9ddb20547a8753c2715871a8f91f6e78` | present | `295297a37b110905e3322a32f03812cdce8bf5923844d8b05cd34e7c652f5f05` | STALE_HISTORICAL_RECORD | Later bootstrap/archive content differs; the historical recorded value is retained. |

## StockfishAdapter historical correspondence

The current synthetic adapter hash is recorded and reproducible: `src/src/simulator/StockfishAdapter.ts` = `c2ae1750d7f9f2edc82e6f2d45538d28ba4786380caf234737fcb42ab0051f55`. The historical snapshots have distinct, independently computed hashes:

| Manifest | Path | Recorded hash | Available file | Actual hash | Status | Explanation |
|---|---|---|---|---|---|---|
| `order19/ORDER_6_CRYPTO_MANIFEST.txt` | `old/.../src/simulator/StockfishAdapter.ts` | NOT_RECORDED | preserved Old snapshot | `3241e2fd20fa3ca9b2c6202778ab89add329b28d6045af56ce767507ed452773` | UNRESOLVED_HISTORICAL_RECORD | The Order 6 historical module manifest did not record this adapter. The historical hash is now computed, but no historical manifest value exists to validate against. |
| same | `f1/.../src/src/simulator/StockfishAdapter.ts` | NOT_RECORDED | preserved F1 snapshot | `b7f5a0a25b16ea9adb4c8830b7090277afec6b8a622c5994648869fd8f195d38` | UNRESOLVED_HISTORICAL_RECORD | Same boundary: source is available and hashed, but the older historical manifest omitted it. |
| `research/RESEARCH_FREEZE_ORDER_6_SHA256.txt` | `src/src/simulator/StockfishAdapter.ts` | `c2ae1750d7f9f2edc82e6f2d45538d28ba4786380caf234737fcb42ab0051f55` | present synthetic adapter | `c2ae1750d7f9f2edc82e6f2d45538d28ba4786380caf234737fcb42ab0051f55` | MATCH_CURRENT_SYNTHETIC | This is a current synthetic-workspace record, not proof of historical Old/F1 byte identity. |

## No silent correction

The three stale values and the absent historical adapter records remain unchanged. The newer full reconciliation is supplemental evidence only.
