# Changelog

## 1.0.1 — 2026-12-10

- Include the Luma boot workaround automatically in Windows and Linux builds.
  Reserve the translation's existing code area without changing allocated pages.
- Restore 2,552 source control labels across 68 archives, fixing dialogue branch
  selection and quest acceptance/progression blockers. English dialogue is retained.
- Include the corrected extended header in mod output and rebuilt 3DS/CIA files.
- Keep the separate Info-menu font diagnostic experimental; issue #7 remains open.
- Preserve the original 1.0 release and existing save data. Rebuild using your
  original decrypted game, then install the complete new output.


## Version 1.0 — local release preparation

The translation is considered substantially complete. This release brings the
verified translation, dialogue pagination, 3D wrapping and spacing, English title
screens, Heliodor rendering repair, and equipped-character badge cleanup together.
Please report major crashes, progression blockers, and broken quests on GitHub.

The new Windows builder supports decrypted CIA input and matching CIA output,
as well as cartridge and mod-folder output. A Python 3 command-line package is
also prepared for Linux, with pinned native extraction/rebuilding tools.

Targeted Azahar tests passed for the latest title screens and badge fix. Broader
playthrough coverage, full Linux game-rebuild testing, and console installation of
newly rebuilt CIAs remain open. Linux CI passed all 44 tests, CLI startup, and
both native-helper execution checks.


## 0.8.10 — November 1, 2026 (experimental progress update)

- Packages all currently verified installed changes since 0.8.9: 1,121 targets,
  with 1,029 unchanged, 53 updated and 39 added; none removed.
- Corrects Humphrey to Vince in 125 active dialogue entries across Octagonia
  regional/inn dialogue and associated party dialogue, preserving wording,
  page breaks, controls, choices and rewards. Both text modes were checked.
- Includes further full paired-English Act 2 dialogue and pagination fixes.
  The latest Sylvando and Hendrik Celestial Sands passages expand from four
  shortened pages to nine full-wording pages, with native automatic speaker,
  page-flow, font, continuation and read-mark checks.
- Includes accumulated scoped regional, story, quest, text-layout and UI fixes
  present in the verified installation. This is not Act 2 or game completion.
- Standard timing only. Existing lute, shop, rendering and UI repairs retained;
  no FPS addon, ROMs, original extracted assets, private references or saves.
- Newest scenes still require ordinary gameplay confirmation. Existing
  releases and tags, including 0.8.7, remain untouched.

## 0.8.9 — October 26, 2026 (experimental Act 2 progress)

- Further scoped full-English dialogue and layout fixes in Puerto Valor,
  Gondolia, Gallopolis and Last Bastion, including Derk, Faris and palace
  residents; battle description and defeat-message corrections.
- 1,082 targets: 1,065 unchanged, 15 updated and two added since 0.8.8.
- Exact builder, clean-source, embedded package and independent reconstruction
  checks passed. No fresh gameplay smoke test has been performed; many scenes
  and service handoffs need human testing. Act 2 and the game remain incomplete.
- Standard timing only; case-specific reporter-confirmed lute fix preserved.
  The startup credit screen is not included. Previous releases remain intact.

## 0.8.8 — October 24, 2026 (experimental Act 2 progress)

- Additional full paired-English dialogue and page/caller corrections in scoped
  early Act 2 / Last Bastion sequences; Angri-La departure and Rab-rejoining
  continuation repairs.
- Further Sylvando parade, arrival, childhood, Rodrigo/Hendrik meeting,
  father-reunion and farewell restorations, plus Gonzalez (nine speeches,
  18 pages) and Dave (five speeches, 13 pages).
- Resolved Dave's original interaction/story-state binding without changing
  ship actor IDs, models or keys. Bounded native getter, caller, page-flow and
  rendering checks passed; ordinary scene gameplay confirmation remains open.
- 1,080 cumulative targets: 982 unchanged, 60 updated, 38 added and none removed
  since 0.8.7. All prior cumulative fixes and the case-specific reporter-confirmed
  Tickington lute fix retained. Standard timing only; no 60 FPS addon.
- Exact builder reconstruction, embedded/Python independent readbacks, clean
  public-source recipe and repository tests are release requirements. Limited
  smoke check: existing-session Sacred Summit 2D rendering and player-confirmed
  menu open/close; not fresh-boot, all-new-scene, 3D or hardware certification.
- Act 2 and the game remain incomplete. Context-dependent text/order, parade
  presentation, some asynchronous/style-specific paths, songs, wider source
  coverage and gameplay testing remain open. 0.8.7 is unchanged.

## 0.8.7 — October 22, 2026 (experimental)

- Restored further scoped regional dialogue in Heliodor/Last Bastion,
  Gondolia, Gallopolis, Lonalulu, Nautica, Cobblestone and Puerto Valor.
- Includes fuller initial/repeat/later replies, checked questions/choices,
  and the full five-page post-banquet/Erdwin's Lantern conversation.
- Affected fixed-page callers and continuation/story-state paths checked;
  original choices, rewards and prior UI/rendering/shop fixes retained.
- Integrates the Tickington lute repeat-conversation crash fix from
  `0.8.6-lute-test1`, confirmed by the original reporter for that case.
  Not universal hardware certification; additional font residency can use
  about 543 KiB when not already loaded. Broader memory testing remains open.
- Standard timing only. The experimental 60 FPS addon is not included or
  supported for this version after uneven menu/movement timing was reported.
- 1,042 cumulative targets: 1,029 unchanged and 13 updated since 0.8.6;
  none added or removed. Translation and whole-game testing remain unfinished.

## 0.8.6 — October 21, 2026 (experimental)

- Further restored book-world and regional conversations, including scoped
  Hotto, Dundrasil, Zwaardsrust, Cobblestone/refugee-camp and Gallopolis text.
- Additional quest request/completion/reward text and affected fixed-page
  caller repairs; original checked choices, conditions and rewards retained.
- Key-item messages, Weather Forecast, dual-wield stats, Tactics, Stats
  subsections, item-drop alignment, record/active-rule/Forge label repairs.
- Skill Builder X caption/prompts, readable shared description proportions
  and reflowed unlock hints. 559 mapped description fields statically checked;
  the newest font/hints still await explicit final player visual confirmation.
- 1,042 cumulative targets: 1,006 unchanged, 34 updated, two added, none removed
  since 0.8.5. Standard timing default; separate matching optional experimental
  FPS addon with rollback. No new FPS or real-hardware certification.
- Translation, broader dialogue/quest-state testing and whole-game regression
  remain unfinished. Prior cumulative fixes retained; no completion percentage.

## 0.8.5 — October 20, 2026 (experimental)

- Further scoped Last Fort/lookout dialogue and full priest paging, preserving
  church services, choices, full wording and previous fixes.
- Correct Hendrik and High Lama names, including camp dialogue nameplates.
- Whole-word enemy/action label wrapping; Royal Slash and two-line Lump Shaman.
- Item-menu Discard/Cancel fitting and removal of the Japanese quantity suffix.
- Forge +0 comparison labels and complete Special Effects heading fitting.
- Camp Forge cooldown paging, single-member reward subject cleanup, Labyrinth
  damage/floor labels and quest-acceptance title wrapping. Some newest scopes
  still lack explicit individual gameplay confirmation; see release validation.
- 104 additional enemy-action name fields: 72 evidence-backed names and 32 full
  direct Japanese-source translations. 178 ambiguous/legacy/context-dependent
  Japanese name fields remain held; no whole-game completion claim.
- Separate optional experimental FPS addon for matching 0.8.5 Azahar mod output,
  with standard-timing rollback. The main builder keeps standard timing. One
  private-test player reports good results; numerical FPS, full timing coverage,
  post-promotion gameplay and hardware are not verified.
- Contains 1,040 cumulative targets: 1,028 unchanged and 12 updated since 0.8.4,
  none added or removed. Prior shop, Heliodor, Stats/font and Labyrinth fixes
  remain. Back up saves; whole-game and hardware tests remain unfinished.

## 0.8.4 — October 19, 2026 (experimental)

- Repairs the reported Heliodor entrance item-shop Buy/repeated-purchase crash.
  The UI allocation repair handles pressure in the original shared pool and
  releases fallback buffers through their owning pool. It does not enlarge
  fixed pools, shorten translations or remove existing fixes.
- Includes installed Act 2 opening dialogue and paging, the two reported
  opening scenes, Emerald Coast warning/follow-up text and a scoped
  Sylvando-arrival speech. The audited opening cutscene scope covers 50
  dialogue entries across eight text archives; it is not all Act 2 dialogue.
  The additional Sylvando speech still needs its own explicit gameplay check.
- Preserves all 0.8.3/0.8.2 translation scopes, English entry banners, readable
  Stats/item-effect menus, Heliodor rendering and the Labyrinth entrance repair.
- Player passed Stats and 10 purchases, shop exit/re-entry and 10 further
  purchases in shop-debug, then the remaining Heliodor/banner, Stats sections,
  Labyrinth, journal and post-tour shop checks. The promoted normal Azahar
  package also passed with no crashes and good text. No hardware pass claimed.
- Contains 1,040 targets: 1,014 unchanged, ten updated and 16 added since
  0.8.3, with no removed targets. Only patch payloads are distributed.

The project remains unfinished. Book-world/return/conditional dialogue,
held journal contexts, captions/notifications and broader gameplay/hardware
regression are still open. Unrelated intermittent 2D crashes are not declared
fixed. Back up saves; historical releases and tags remain unchanged.

## 0.8.3 — October 18, 2026 (experimental)

Includes all 0.8.2 translation work, with no removed targets. Repairs the
reported Heliodor road/city rendering regression through shared-archive
storage repairs and standalone font loading. Restores Stats subsection text
with a one-byte font-residency table correction; no new native instruction
hooks are added. Full wording, glyphs, menu layouts, English entry banners
and the Labyrinth repair are preserved.

The cumulative package has 1,024 targets: four updated and one added, with
1,019 unchanged from 0.8.2. The final combined build passed player checks in
Azahar for Heliodor, Stats, Labyrinth and the quest journal. This is not a
completed translation, whole-game/hardware certification, or a general fix
for unrelated intermittent 2D crashes. Back up saves.

## 0.8.2 — October 15, 2026 (experimental)

## Translation and readability update

This experimental release includes the installed translation work and menu fixes through October 15, 2026. It is not a complete translation.

### Included and checked

- Readability repairs for quest journals, item and recipe descriptions, Forge Records, monster and other record screens. Full wording is retained in the repaired scopes.
- English item-detail special-effect labels and outfit conditions, including the accented outfit text, with adjusted layouts.
- Skills, Pep Powers, Special Equipment Effects, Fun-Size Forge, Spells and Stats All layout repairs. The safe status-menu repair is included, not the earlier crashing test version.
- Further reviewed book-world dialogue, journal text, full quest titles and three full secondary request captions. Original choices and quest mechanics remain intact.
- The Timeless Labyrinth entrance repair. The player confirmed successful entry and re-entry, plus journal, Stats and Spells regression checks in Azahar. This does not establish a general fix for unrelated 2D crashes.
- All earlier cumulative native fixes are retained. The patch package contains 1,023 active targets: 15 updated, four added and 1,004 unchanged since 0.8.1, with no removals. All 551 quarantined files and private uninstalled preparations are excluded.

### Still unfinished

- Remaining book-world and earlier-return dialogue audits, conditional routes and shared text.
- Journal fields that need safe player-name/context handling, native-versus-PC quest mechanic differences, and held captions and notifications.
- Whole-game regression, alternate quest states, ending pacing and real-hardware testing. The newest three request captions have offline fit/build checks but still need in-game readability checks.
- Previously reported intermittent 2D battle/map crashes outside the tested Labyrinth entrance remain unresolved.

The repository completion checklist distinguishes completed scoped work from outstanding work; no reliable whole-game completion percentage is claimed. Back up saves and avoid mixing old overrides with a newly built patch. The download is an unsigned Windows patch builder, not a ROM or a bundle of original game files.


## 0.8.1 — October 14, 2026 (experimental dialogue and journal update)

- Adds bounded initial-mansion dialogue and further Kiefer/Roamer, Chateau
  Felix, Jessica/Rosalind, Quester's Rest, Go Fygger, Galapagone and Rebirth
  Rebuffed dialogue, names, book continuations and earlier-return corrections.
- Adds full Imperial Pantry dialogue and journals, reviewed secondary captions,
  and a checked 66-field subset of For Eliza village/return dialogue. Full PC
  For Eliza title and journals are included; all wording is retained.
- Preserves original choices, commands, gameplay effects and previous fixes.
  The cumulative IPS is unchanged. Conditional or stored-only dialogue remains
  explicitly conditional; no new trigger or quest mechanic is invented.
- Packages 1,019 active targets: seven updated, five added, 1,007 unchanged
  from 0.8.0, no removals. Excludes 551 quarantined files and private stages.
- **Unfinished:** remaining book worlds, earlier returns, rehearsal and other
  conditional routes, shared held text, long captions/notifications and human
  gameplay/hardware testing. All 53 For Eliza fields dependent on unresolved
  native dialogue-context behavior remain unchanged. Later Mad About Maps
  preparations are not included in this frozen release.
- Known intermittent 2D battle/map crashes remain unresolved. This is not a
  completed translation, whole-world certification or stability fix. Historical
  releases and tags are preserved.

## 0.8.0 — October 12, 2026 (experimental Tickington and book-world update)

- Corrects bounded Tickington opening, return, first-altar, guild and elder dialogue against actual paired PC 2D resources, including speaker names.
- Adds bounded dialogue, book, quest and continuation passes for Damdara, Galenholm, Tantegel, Moonahan, Cannock, Erdrick's Home, Rose's Room, Whealbrook, Weaver's Peak and Alltrades Abbey. Includes Academy acquisition and the separate quest74 successor/return scope; no whole-world completion claim.
- Retains full applicable PC wording, explicit extra pages and original choices/gameplay controls, with documented native-only/mechanics differences.
- Includes scoped journal text-fit refinements and the native notification loader's 90-to-108 count-check repair. All earlier cumulative fixes remain.
- Packages 1,014 active targets: 13 updated, 18 added, 983 unchanged from 0.7.0; no removals. Excludes 551 quarantined files and all uninstalled/private preparations.
- Initial mansion/rehearsal work, remaining hub/book worlds, earlier returns and held fields remain incomplete. Notifications4816/5008 and secondary129944 stay unchanged.
- Known intermittent 2D battle/map crashes remain unresolved; human ending and regional gameplay checks remain pending.

## 0.7.0 — October 11, 2026 (experimental regional and ending update)

- Includes the installed regional passes for Phnom Nonh, Sniflheim, Arboria and
  surrounding areas, Angri-La/Mount Pang Lai, Havens Above, Battleground/Fortress,
  Fallen Haven, Tower of Lost Time, Drustan trials and Radiant Expanse.
- Uses complete paired PC English where equivalents exist, with documented
  faithful Japanese fallback for native-only differences. Includes explicit
  2D/3D/sibling/timeline/choice page continuation and scoped text-fit repairs.
- Includes 94 reviewed final-ending text fields, credits/control paths and
  final-page-only choices. A two-page movie caption adds a scoped frame-1580
  page between original frame-1510 and frame-1650 actions. Movie pacing and
  ending choices/save/return still require human gameplay testing.
- Retains the player-confirmed Veronica/Sylvando battle formatter correction,
  earlier IPS repairs, Memories titles, item/menu and regional fixes.
- Packages 996 active patch targets: 224 updated, 209 added, 563 unchanged from
  0.6.0 and no removals. Excludes all 551 quarantined files, uninstalled stages,
  original game archives, saves, keys and private PC-reference material.
- Tickington/book worlds, earlier-town return-state audits and shared held
  fields remain unfinished. No whole-game or real-hardware certification.
- **Known issue:** the previously reported intermittent 2D battle/map crash
  remains deferred and unresolved; this release does not claim to fix it.

## 0.6.0 — October 9, 2026 (experimental regional dialogue and Memories update)

- Packages the current installed translation progress since 0.5.3: regional
  story/NPC/book/party work covering Puerto Valor, Lonalulu, Nautica and
  L'Académie, plus related earlier-scene corrections. This is not a claim that
  these regions or all their alternate states are complete.
- Retains full English dialogue in the repaired scopes, using matched PC text
  where available and documented faithful Japanese fallback for 3DS-only lines.
  Includes explicit extra-page call repairs for reviewed 2D and 3D scene paths,
  addressing cases where appending text pages alone did not call the next page.
  Runtime coverage remains scene-specific, not universal playback certification.
- Completes the referenced Memories title tables: 888 scene-title display fields
  across 444 entries and 53 chapter headings. 540 scene fields and 28 chapter
  headings use unique exact Japanese-to-PC-English matches; remaining labels
  use faithful fallback or retained reviewed English. Existing manual versions
  with exact PC counterparts are replaced. Full titles are retained, with narrow
  text sizing for the 43-character maximum, rather than truncation. The player
  confirms that the latest memory-title/menu update works in Azahar.
- Includes Memories headers, Yes/No and 2D/3D/Cancel choices, replay prompts,
  quest-status badges, Detailed Records formatting, Battle Record heading,
  Magical Mending sizing, school quest title/reward fit, jewel-shop farewell and
  mini-medal screen work. Adds 26 localized area-title artwork targets. Wider
  visual/runtime testing remains necessary.
- 787 patch targets: 72 existing targets updated, 54 added, 661 unchanged
  payloads retained from 0.5.3, no removals. All 551 quarantined old files and all
  uninstalled stages are excluded. Older public releases and assets are unchanged.
- The exact native Windows builder passed three complete builds, all target
  hash/size/path readbacks, GUI success/cancellation and pinned tool-download
  checks, independent embedded patch-only reconstruction and a Defender file
  scan. The rebuilt ROM passed content/integrity readback of all 21,250 RomFS
  files and three ExeFS files. See [validation](docs/release-validation.md).
- **Known issue:** crashes reported during 2D battles and map movement remain
  undiagnosed. This release does not fix those crashes and has not been tested
  on real hardware. Existing bridge, shared-graphics and character-name repairs
  are retained; their earlier limited passes do not certify this new version.
  The translation and school NPC/book/quest/party pass are still incomplete.

## 0.5.3 — October 7, 2026 (experimental dialogue, UI and rendering update)

- Includes 175 recently installed translated dialogue fields across 38 cutscene
  packs. Eight previously private translations in the Sinderella/Whambelina
  scene are also retained and packaged; they are separate from the recent 175.
  Two original heart glyphs remain intentionally. Existing-English quality
  corrections and a Rab-note reflow are counted separately, not as new Japanese
  translations. The full Octagonia NPC/quest/party/alternate-state audit is not
  complete, and untranslated or held lines remain.
- Repairs the Hold to Skip texture while retaining the separate Y icon, and
  adjusts the equipment Stat Changes heading, Magical Might/Mending label sizing
  and Rotate footer spacing. UI changes have file/layout checks, not universal
  rendered-fit clearance.
- Restores the exact original graphics-resource suffix and addresses in
  `syscmn.pack` while retaining all 68 current payloads, including compact English
  item text. The player reports correct Octagonia and Heliodor 3D rendering in
  Azahar. Controlled Octagonia tests cleared the failure with all overrides off
  and with only syscmn off, then passed with this repair. The internal graphics
  consumer dependency is not diagnosed; this is not a whole-game rendering claim.
- The player confirms the Church crash fix passed on real hardware with 0.5.2.
  This supersedes the earlier unresolved report for that tested version, but is
  not hardware validation of the new 0.5.3 graphics layout. The existing bridge
  fix and character-name IPS remain byte-for-byte unchanged.
- 733 patch targets: 42 updated and 691 byte-identical payloads retained from
  0.5.2. No targets are added or removed. Unrelated newer private overlays and
  six uninstalled private dialogue fields are not included. Older releases and
  their assets remain unchanged. See [release validation](docs/release-validation.md).
- Experimental prerelease: new-version hardware, full gameplay, all rendered
  layouts, comprehensive translation and clean-host compatibility are not
  certified. Original ROMs, saves and private references are not distributed.

## 0.5.2 — October 4, 2026 (experimental Heliodor rendering repair)

**Not tested on real hardware.** This is an emulator-tested, scoped repair,
not a stable or fully translated release.

- Compacts item-text storage in `syscmn.pack`, removing superseded text pools
  and sharing byte-identical strings of the same encoding. Item data shrinks
  from 811,072 to 394,652 bytes; the archive shrinks to 866,408 bytes.
- Preserves every effective English item name and description, ASCII resource
  string and original gameplay value across all 2,875 item records. The other
  67 archive payloads and archive metadata are retained. Original shader-file
  alignment is preserved; alignment alone did not resolve the tested symptom.
- The player reports correct Heliodor rendering in Azahar with the compact
  variant. Controlled tests reproduced the error with the previous translated
  item entry and cleared it with the compact entry. This supports the tested
  storage-level remedy, not a diagnosed GPU fault or allocation threshold.
- Retains the eight-byte bridge crash repair and native Windows builder from
  0.5.1. Earlier limited hardware bridge testing is not hardware validation of
  this new version. There are no new translations: 733 targets, one changed
  and 732 unchanged relative to 0.5.1. Private newer dialogue overlays are not
  included in this focused release.
- Hardware Heliodor rendering, the Church exit crash, other reported crashes,
  full gameplay and rendered text fit remain unverified or unresolved. Earlier
  Python execution failures remain unexplained. Avoid old external overrides
  when testing the newly built ROM; preserve saves and recoverable backups.

## 0.5.1 — October 4, 2026 (experimental hardware-crash hotfix)

Focused bridge-crash repair, not a whole-game stability or rendering fix.

- Repairs the known crash occurring shortly after crossing the Heliodor bridge
  on real hardware. The player reports that the private diagnostic ROM now
  passes the previously crashing bridge/walking test. This is a limited,
  user-reported hardware test, not an independently observed full playthrough.
- A text importer mistook four packed enemy-category/flag values for relative
  text pointers, because their arithmetic happened to land after `&&&&` markers.
  Resizing enemy text changed those numeric values. The supplied ARM11 dump
  shows enemy 63 selecting an invalid category, followed by a null+0x60 read.
- Restores the original category values for enemy records 63, 471, 472 and 483.
  Exactly eight bytes in `romfs/gamecmn.pack` differ from 0.5.0. All existing
  English, archive layout, other game data and the Veronica/Sylvando IPS remain
  unchanged. There are no new translations: 733 targets, one changed and 732
  unchanged relative to 0.5.0.
- Maintainer heuristic marker/CharacterIEData imports now fail closed on text
  changes without a typed pointer schema. Exact no-op output remains available;
  typed TextBlock dialogue import does not rewrite numeric pointer lookalikes.
- Replaces the release builder with a Windows-native C#/.NET Framework 4.8 GUI,
  retaining both mod-folder and `.3ds` outputs without Python. The previous
  engine's execution-failure cause remains unknown. The exact native candidate
  passed 66 synthetic checks per trial, three complete 733-target builds and
  independent output/input checks. Its ROM matched the hardware diagnostic byte
  for byte; independent readback verified 21,250 RomFS files, three ExeFS files
  and all content hashes/IVFC levels. See [verification scope](docs/release-validation.md).
- Wider source/structural screening is not a complete corruption clearance.
  Unsupported schemas and suspected fields remain held, not silently repaired.
  The separate Church of Guidance exit crash and emulator rendering issues are
  not established as fixed. Translation, screen-fit and whole-game gameplay
  validation remain incomplete. Clean-Windows and Windows 8 are unverified.
- Possible Heliodor rendering regression: the player supplied a hardware photo
  showing duplicated town-map imagery on the upper screen, missing 3D scenery
  and purple objects. This resembles the earlier rendering error, but recurrence
  with clean diagnostic inputs is not confirmed. A clean-install test without
  leftover external patch files is pending. This hotfix does not claim to repair
  that rendering issue.

## 0.5.0 — October 2, 2026 (experimental prerelease)

Not fully translated, not stable, and not a hardware-crash repair. The frozen
candidate passed packaged-builder verification; the player reported it was
good to go after the requested limited in-game spot check. This is not an
independently observed or comprehensive gameplay/visual validation.

### Completed implementation and file-verified scope

- The regional secondary-display translation pass converted and locally
  installed **7,588 Japanese fields: 6,302 dialogue and 1,286 speaker labels**.
  Counts include repeated fields; these are not unique conversations or a
  whole-game completion percentage. Five English-only quality corrections
  are recorded separately and do not reduce the Japanese backlog.
- Covered work includes regional NPC conversations, story-related exchanges,
  party/book-entry dialogue, quest instructions and canonical speaker captions.
  Original 3DS directions and mechanics were retained where XI S differs.
- Each approved batch checked whole original display-field membership,
  original/current source equality, ordered dynamic controls, unchanged gameplay
  bytes, archive metadata and non-target entries, no-op rebuilds and exact hashes.
  Local installation used closed-emulator checks and exact recoverable backups.
- Dialogue was checked at a conservative 24 cells by three lines, reserving
  eight cells per player-name substitution. Captions received separate length
  checks. These are static checks, not proof of every rendered layout.
- The frozen release contains **733 targets: 111 updated, 622 unchanged,
  no additions and no removals** relative to 0.4.0. Previously included battle,
  map/UI, tutorial, item and character-name work is retained. The verified
  Veronica/Sylvando display-only IPS is unchanged; saves are not rewritten.

### Unverified layouts and gameplay

- New dialogue, captions and map/UI layouts need broader in-game visual testing.
  A release spot check is a limited regression check, not a full playthrough.
- Comprehensive image-embedded and executable-text audits remain unfinished.
  Whole-game, all-dialogue and all-Tickington completion are not claimed.
- Clean-Windows/Windows 8 execution and real-hardware compatibility remain
  unverified. Builder results on this Windows host must not be generalized.

### Ambiguous or remaining text

- A fresh broad regional inventory reports **356 Japanese candidates across
  26 packs**. It includes unsupported fields, duplicates and numeric values
  that resemble pointers, not 356 confirmed visible conversations.
- A separate structural investigation identified alternate-layout prose and
  numeric pointer lookalikes. Unsupported numeric fields and unproven alternate
  text were left untouched; false candidates are not counted as translations.
- Other text inventories have different scopes and can overlap; do not add them
  together. Remaining enemy-action text and held letters/instructions documented
  in 0.4.0 are not implicitly completed by this regional pass.

### Unresolved crashes and rendering issues

- Reported New 3DS 3D-mode crashes at the Heliodor bridge and Church of Guidance
  exit remain unresolved. 0.5.0 is not a crash fix and is hardware-untested.
- The intermittent battle-entry atlas flash also reproduced fully unpatched in
  Azahar. Its cause is unconfirmed; no renderer/settings/cache repair is claimed.
- Existing patch-only hardware diagnostic controls are separate from this release.

## 0.4.0 — October 1, 2026 (experimental prerelease)

Translation progress, UI improvements and character-name repair. **This is
not a complete translation or a hardware-crash repair.** The frozen package
contains **733 patch targets**, versus 577 in 0.3.2: 156 added targets, 56 updated
targets and 521 unchanged targets. No previous target was removed. Target counts
are files, not dialogue lines or a completion percentage.

### Character-name repair — player confirmed

- Restored the final letters of Veronica and Sylvando on the player's tested
  menu/battle screens. The original runtime name field stores only seven UTF-16
  characters; increasing it would overwrite adjacent level data. The repair
  supplies separately terminated full names on the shared display paths instead.
- The corrected patch passed 62 offline ARM tests, including the original
  manager accessor, register/flags/stack preservation, unrelated/null pointers
  and unchanged character data. The player confirmed the corrected build fixed
  the problem. This is not an exhaustive test of every consumer or real hardware.
- Saves and stored character-name fields are not rewritten.

### Battle text, menus and readability

- Added reviewed enemy action names, songs, dances, breath attacks, physical
  attacks and summon labels. Repaired two damaged actor substitutions; preserved
  dynamic controls and gameplay metadata in the reviewed replacements.
- Reworked selected spell/action descriptions, spell-list readability, required
  equipment labels, enemy targeting text and the monster-mount message.
- Corrected selected inventory Cancel/Filter labels, item ownership messages,
  equipment statistics, party stat labels, profile titles and field status text.
- Improved Line-Up name/stat layouts, Tockle sorting and profile labels/value
  placement, Zoom destinations, adventure guidance and selected title/records
  captions. Added further reviewed map labels and location artwork.
- These changes have file-level validation; most still need broader rendered
  fit and gameplay testing. They are not claims that every battle/menu is complete.

### Story, party talk and regional dialogue

- Added reviewed party-talk archives and story/NPC follow-ups, including Hotto,
  Gallopolis/Faris, Michelle's farewell, Rab-related dialogue, Sniflheim and
  Arboria scenes. Existing quest, tutorial, forge and covered Tickington work
  from earlier versions is retained.
- The latest October 1 away-work batch alone installed 155 enemy display fields,
  161 scene/NPC dialogue fields, 18 speaker-name fields and 93 map/UI panes across
  21 archives. These are scoped field/pane counts, not unique conversations,
  and do not represent the entire change list since 0.3.2.
- A held 19-field letter and a quest instruction with unresolved canonical names
  were excluded. Unreviewed bulk machine-translation drafts are not included.

### Remaining work and critical warnings

- **New 3DS 3D-mode crashes at the Heliodor bridge and Church of Guidance exit
  remain unresolved.** They were confirmed on 0.3.2; 0.4.0 is not hardware-validated
  and must not be presented as a fix. See [issue #1](https://github.com/Kenzie-1377/dqxi-3ds-english-patch/issues/1).
- An intermittent battle-entry texture/atlas flash was also reproduced in a
  repeated unpatched Azahar comparison. Emulator involvement is suspected,
  not confirmed; this release does not claim to fix it or change renderer settings.
- The latest separate inventories find 282 Japanese enemy-action fields,
  7,944 regional secondary candidates and 5,588 broad structured/layout candidates.
  These are different, overlapping scopes with blind spots and inactive/duplicate
  records. **Do not add them together or derive a completion percentage.**
- Regional dialogue, party talk, Tickington/book worlds, image/executable text,
  names retained in older saves, translation accuracy and screen fit still need
  further review and in-game coverage. Hotto's first-visit title remains unverified.
- Clean-Windows/Windows 8 compatibility and the new name repair on hardware are
  untested. Back up saves/mods; use a normal game save rather than an old save state.

See [the scoped completion checklist](docs/completion-status.md) and
[validation evidence](docs/release-validation.md). Use your own supported
decrypted Japanese game. No ROM, full game archives, saves, keys or emulator
are distributed. This unsigned builder produces a new ROM or mod folder;
it does not modify your original ROM or saves.

## 0.3.2 — September 30, 2026 (experimental; hardware crash confirmed)

This updates the public builder to the latest locally installed translation
snapshot: **577 patch targets** (575 archive deltas, one Hotto location-image
delta, and one executable IPS payload). It adds reviewed Hotto and party dialogue,
restored 2D camp/forge and other UI text, selected Tickington name/menu fixes,
and screenshot-led corrections. The builder now includes standalone `.bch` image
patches. All targets rebuilt from matching original inputs and matched the local
installed files by SHA-256.

**This is not a bridge-crash repair or a complete translation.** A New 3DS
tester confirms that 0.3.2 still crashes when crossing the bridge toward
Heliodor, and also crashes when leaving the Church of Guidance. The tester
reports that the earlier Heliodor rendering error is no longer visible, but
that improvement needs broader validation. A previous compact variant crossed
the bridge in Azahar; emulator success did not predict hardware stability.
The Hotto title's first-visit appearance and saved Tockle-name behavior are
untested. The covered text audit still finds 8,708 Japanese fields with zero
parse errors; a corrected later scan identified 8,328 Japanese secondary
candidate references outside that audit after excluding 270 false pointers
embedded in other strings. This newer scan includes local work after 0.3.2;
the counts are not confirmed active dialogue. Keep backups of saves and mod files.

## 0.3.1 — September 29, 2026 (experimental, hardware-unverified prerelease)

This is a **translation-progress update, not a crash fix**. It has **575 patch
targets** (574 archive deltas and one executable IPS payload), versus 566 in
0.3.0. It was built from the last validated installed translation snapshot.
Pending bridge-test variants, uninstalled party-talk work and uninstalled title
assets are not included.

### Changes since 0.3.0

- Added carefully reviewed story and party dialogue, regional conversations,
  Tickington and book-world follow-ups, battle/UI text fixes, and screen-fit
  revisions. The installed-work ledger records 3,877 BXON text update events,
  874 layout-pane update events, one image, and six hidden raw-pool corrections
  since 0.3.0; these are work events, not a count of distinct game lines.
- Rebuilt all 575 patch targets from matching original inputs and independently
  matched all 575 outputs to the validated installed snapshot. This structural
  check does not establish real-hardware stability or visual fit.

### Critical known issue and remaining work

**The New 3DS 3D-mode crash while crossing the bridge toward Heliodor is
unresolved.** It was reported with 0.2.0 and 0.3.0; 0.3.1 has **not** been
tested on hardware or shown to fix it. The translated `gamecmn.pack` is a
leading suspect, and first-visit Heliodor graphics corruption has also been
reported. See [issue #1](https://github.com/Kenzie-1377/dqxi-3ds-english-patch/issues/1)
and the [diagnostic tests](diagnostics/bridge_0_3_0/README.md). Back up saves
and mod files before testing. This release is not recommended as a way to get
past that bridge.

The latest effective-overlay text audit still finds 9,031 Japanese-containing
records in its covered archive formats, with zero parse errors. That audit has
known blind spots: top-level archives, embedded images, executable text and
runtime visibility are not comprehensively resolved. Tickington and wider
gameplay/fit checks remain open. No ROM, complete game archive or save is
distributed.

## 0.3.0 — September 29, 2026 (experimental prerelease)

This patch has **566 targets** (565 archive deltas and one executable IPS
payload), up from 518 in 0.2.0. It is still a partial translation.

### Changes since 0.2.0

- Translated and reviewed the Tickington opening, its book-world cutscenes and
  party talk, and ordinary Tickington NPC and book dialogue in the covered text
  archives. Twenty identical internal dummy-label fields were deliberately left
  untouched; they are not ordinary dialogue.
- Added reviewed story, regional NPC, book and party conversations across the
  main game, including previously missing cutscenes and scripts. All 314
  cutscene fields missed because their archives were absent from the earlier mod
  overlay are now English in the covered text audit.
- Shortened and reflowed accolade titles and descriptions, including the
  "You Shall Not Escape Me!" screen. Adjusted campfire time labels, Pep Power
  selection and descriptions, and several battle lower-screen labels to fit
  their boxes. The player confirmed the latest Pep/battle follow-up looked good.
- Preserved original game logic and control tokens in reviewed replacements;
  rebuilt archive entries and installed hashes were checked before packaging.

### Remaining work and limitations

- A fresh effective-overlay audit finds **12,472 Japanese-containing text
  fields** in the covered BXON/BFLYT formats: 7,526 in modded packs and 4,946
  in original packs not yet overlaid. The largest groups are party talk (5,376),
  UI layout text (4,524), other scenario/cutscene text (2,434), scripts (116),
  and region fields (22, including the 20 dummy labels). These are audit hits,
  not a claim that every field is independently player-visible.
- Image-embedded and executable text have not had a comprehensive audit.
  Untranslated text may therefore exist outside those counts.
- The Tickington, accolade and later story changes still need wider in-game
  visual testing. Text wrapping, display transitions, names cached in saves,
  translation accuracy and real-hardware compatibility remain open checks.
- The old bulk machine-translation draft was not included because spot checks
  found serious errors. This release is not a promise of full-game English.

Use your own supported decrypted Japanese game. Back up saves and load a normal
in-game save instead of an old save state. No ROM, complete game archive,
emulator or save is distributed.

## 0.2.0 — September 20, 2026 (experimental prerelease)

This release updates the translation data, not just the builder. It contains
518 patch targets, compared with 379 in 0.1.1. The game is **not fully translated**.

### Translation progress

- Completed the audited quest journal, rewards and quest-related NPC pass,
  including 2,038 reviewed NPC passages across 20 region archives. The final
  audited scope checked 4,255 dialogue references, 89 title references and
  621 journal/reward references with no Japanese remaining. This does not cover
  every unclassified story or party conversation.
- Translated 2,189 distinct Japanese battle messages across three checked battle
  tables (3,147 references), preserving dynamic substitutions.
- Updated 1,681 speaker-name references across 23 archives. Other speaker names
  and character dialogue still remain untranslated.
- Completed all 222 populated heading/body fields in the shared tutorial table
  (72 active pages), with 2D and 3D layout adjustments.
- Translated forge flourishes, prompts, commands and status text; corrected
  substitution order and redrew three forge text graphics in English.
- Includes recap translations and earlier battle-command, victory-message,
  tactics, equipment, statistics and menu-label fixes.

### Item and display corrections

- Audited all 2,845 item records against the original typed records; corrected
  or standardized 726 names. Leather Hat is no longer called Leather Armour,
  and Crimson Catsuit is no longer incorrectly named Trodain Togs.
- Restored 159 damaged numeric values across 158 items from the original data.
  All item gameplay metadata now matches the original records byte for byte.
- Applied item-screen text-fitting changes across 484 panes in nine UI archives,
  including names, detail buttons and descriptions.
- Corrected a subsequent readability experiment that caused overlapping letters:
  normal spacing is restored across 194 affected panes. Wider letters are retained
  only on applicable proportional-font panes.

### Still to do / known limitations

- Broader story/party dialogue, some speaker names and guidance, and some map or
  banner graphics remain Japanese. Completed audits are scoped, not game-wide proof.
- The latest monster-list spacing correction has passed file checks but still
  needs in-game confirmation. Some item names may remain too narrow; layout and
  readability are not considered finished.
- Tutorial, forge and item layouts need further in-game visual testing. Expect
  rough translations and other display issues.
- Older save-slot labels can retain Japanese text stored in the save itself.
  This patch does not rewrite saves.
- Real-hardware compatibility and a separate clean-Windows test remain unverified.

Use your own supported decrypted Japanese ROM. Back up saves, use a normal
in-game save rather than an old save state, and do not mix versions of mod files.
No ROM, full game archive, emulator or save is distributed.

## 0.1.1 — Builder compatibility fix

- Handle decrypted ROMs with stale encryption flags.
- Improve rebuild logging and verification tests.
