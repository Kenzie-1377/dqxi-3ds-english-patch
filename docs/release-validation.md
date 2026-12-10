# Version 1.0.1 validation

Version 1.0.1 retains the 1.0 translation and integrates the Luma boot workaround
and source dialogue-branch label repair. The manifest covers 1,257 output files,
including a 1,024-byte extended header reconstructed from the user's own game.
No game extended header is distributed.

The Windows executable and Python engine reconstructed all 1,257 files with
identical hashes. All 47 automated tests and the Windows native self-tests passed.
A full Windows CIA rebuild passed container/content hash verification and an
independent extended-header readback. Its fixture used synthetic outer CIA
metadata with the original game NCCH; this does not certify retail CIA installation.

The branch repair restores 2,552 control labels in 90 dialogue members across
68 archives. Native branch lookup checks covered 15,312 comparisons; targeted
quest-flow checks covered 36 cases and Cobblestone choice checks covered 30.
Displayed English text and behavior fields were preserved. The Heliodor archive
retains its validated footprint. One structurally different script archive was
held out rather than guessing its group mapping. This is not a full quest audit.

Players reported successful hardware boot and quest progression with the test
fixes. The issue #10 report repeated one package link, so its exact combination
of test packages was not established. Comprehensive hardware testing, a full
playthrough, and retail CIA installation remain unverified.

The Info-menu freeze in issue #7 remains unresolved. Its font diagnostic is
excluded from this release. See the original 1.0 tag for its historical audit.
