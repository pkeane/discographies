# Discographies

One folder per artist. Each has `images/` (phone photos of the discography pages in a CD box set book, added by Peter)
and `index.html` (built by Claude: one self-contained page, no dependencies, no build step).

Done: `red_simpson` (one book, 175 entries), `johnny_cash` (three books, 490 entries), `chet_atkins` (two books, 340 entries),
`johnny_horton` (one book, 291 entries), `carl_smith` (one book, 143 entries),
`ray_price` (one book, 287 entries),
`eddy_arnold` (two books, 146 entries; the second book is a single CD with only its own 25 titles, and both number from 001),
`hank_williams` (539 entries, from an appendix in a biography, not a CD book: no entry numbers, one column of first issues, no CD positions),
`skeets_mcdonald` (one book, 143 entries),
`jerry_lee_lewis` (Smash/Mercury only, 542 entries; an LP-era Bear Family discography: no CDs, so no CD field or view; several O records per session allowed; track timings in the book left out),
`hank_thompson` (two books, 602 entries; both number from 1; several O records per session allowed; T/ST/DT numbers combined in the Albums view),
`tommy_collins` (one book, 148 entries; no CD positions in the book),
`wynn_stewart` (one book, 288 entries; a second part, Demos, numbers from 01),
`eddie_cochran` (one book, 210 entries; the last 28 numbers are sessions for other artists, one H per artist; the book does not list disc 6),
`blue_sky_boys` (one book, 126 entries; no CD positions in the book, so no CD field or view; built from `jerry_lee_lewis`),
`red_foley` (one book, 187 entries; no LPs in the book, so the LP field holds World transcription discs; built from `eddie_cochran`; the People code also lists groups and the members named in brackets),
`floyd_tillman` (one book, 173 entries; the book has one LP/CD column, split here; A and B sides of a single are grouped by `side()`; built from `red_foley`),
`gene_vincent` (one book, 226 entries; demos numbered separately in the book are Demo 1–7; T 1342 mono and ST 1342 stereo are separate albums; `setOf()` gives the CD number; built from `floyd_tillman`),
`rich_r_tone` (a label, not an artist: one book, 392 entries, 97 artists, one H per artist; no entry numbers in the book, so running numbers added;
side and control-number fields; no LPs, so a Records view and an Artists view in place of Singles and Albums; the book's long notes are given as short
summaries in other words, not copied; G, R and O records at the end hold the book's release date list, shown in the Release dates view;
nos. 383–392 are only in the book's label discography, which was also used to correct CD positions; built from `gene_vincent`),
`lefty_frizzell` (one book, 336 entries: nos. 1–244, three rehearsal titles printed 000, A numbers, and demos and transcriptions numbered D and R here; the book has no
CD positions, so they are from MusicBrainz, matched by order and title; `SAME` lists titles put together in Songs A–Z; built from `floyd_tillman`),
`tennessee_ernie_ford` (two books, 284 entries: nos. 1–259, 198A and two printed 0, then 01–22 from the single CD BCD 17541, whose positions have no disc number; the last T field `sacred` marks titles printed in red in the book, which
are not in the CD set; the producer field also holds `Arrangement: name`; "Capitol" left out of single numbers; `side()` groups the EP number spellings;
built from `lefty_frizzell`),
`jimmy_martin` (one book, 146 entries; DL and DL7 numbers combined in the Albums view by `side()`; signs * # + tie titles to credits; `songKey()` keeps the two
songs called "Homesick" apart; the book itself lists the LP titles; built from `tennessee_ernie_ford`),
`rose_maddox` (two books, 208 entries: nos. 01–96 Columbia, with the Maddox Brothers and Rose, and 001–111 and 009A Capitol; the books have no CD positions,
so they are from MusicBrainz, matched by title; the second S field holds the artist name used or the session number; built from `jimmy_martin`),
`bobby_bare` (one book, 139 entries: nos. 1–138 and one printed 00; only the recordings on the CD set, not all of 1972–1983; engineers are at the end of the
personnel; a producer field with two names is split at " & "; `side()` treats "PB-10037" and "PB 10037" as one number; built from `rose_maddox`),
`sons_of_the_pioneers` (two books and a web list, 392 entries: nos. 1–272, Standard Radio transcriptions, and 001–106 with A and B takes, RCA Victor and Coral 1945–1954; nos. 1–151 are from
the Tumbleweed Trail Project list, which also gives the lead singers of nos. 1–272 (an extra last T field), with CD positions from MusicBrainz; the book of that set, *Songs Of The Prairie* BCD 15710, has not been seen. The second book was read from small, blurred web images in `images/`, checked against Praguefrank and MusicBrainz; CD positions of that set are from MusicBrainz. "Vi" added to
single numbers; the transcription disc is in the singles field and has a Discs view; names printed without a part are kept without one; built from `everly_brothers`),
`george_jones` (four books, 645 entries: Starday/Mercury nos. 1–175, United Artists 1–151, Musicor 1–160 and 161–291, so numbers repeat; "UA" added to United
Artists single numbers; `SIDE` and `side()` group the different spellings of LP and EP numbers; dealer sheets were found for all four sets and agree on CD positions;
built from `bobby_bare`),
`eddie_noack` (two books, 148 entries: nos. 1–118 with A numbers and three demos printed 00, and 1–24, so numbers repeat; the second set is a single CD, so its
positions have no disc number; `side()` joins "Del-Rio" and "Del Rio"; dealer sheets agree on CD positions; built from `george_jones`),
`merle_travis` (one book, 156 entries: nos. 1–141, with A numbers and 10 printed 000 that are not on the CDs; the book has no CD positions, so they are from
MusicBrainz, matched by title and order; "Ca" added to Capitol single numbers; built from `eddie_noack`),
`uncle_dave_macon` (one book, 324 entries: nos. 1–220, live shows and home recordings 1–64, and 40 numbered 0 that are not by Macon; no producers; the last T field
is the artist credit in the book's letters (UDM, SH, ...); `_12_` in a master number marks digits underlined in the book; a title with no CD shows "lost" (red in the book) or,
if numbered 0, "not by Macon" (blue in the book); dealer sheet agrees on CD positions; built from `merle_travis`),
`bob_wills` (one book, 344 entries: nos. 1–251 with A and B takes, six printed 000, and airchecks 1–5; the last T field is the vocal credit; "Co 37701/20280" is kept as one
record; `side()` joins small press runs under one number; the book gives LPs mostly for takes not on 78s; no dealer sheet, but MusicBrainz agrees on all CD positions; built from `merle_travis`),
`everly_brothers` (three books, 496 entries: Columbia/Cadence nos. 01–44, radio shows and demos numbered R1–R12 and D1–D4 here (titles only, from the CD case), Warner Bros. 1–196, and 162–373, so numbers repeat; the third book lists the sessions of March–November 1965
again, so each recording is entered once under its number in the second book, with the third book's number in an E note; "WB" and "RCA" added to single numbers; engineers, supervisors and arrangers are at
the end of the personnel; dealer sheets for 16511 and 16791 and the Bear Family web page for 15618 agree on CD positions; built from `george_jones`),
`flatt_and_scruggs` (one book and a web list, 420 entries; the book has no CD positions, so they are from the Bear Family web page, which leaves out the first track of each disc; the book gives only
the first LP of each title; "Mer" and "Co" added to single numbers; `side()` joins two misprinted numbers to the right ones; nos. W001–W308, August 1959–1969, are from the ibiblio list (see `bill_monroe`), with CD positions from photos of the CD cases;
Peter owns BCD 15559 and BCD 15879 without the booklets, so do not ask for photos of them; built from `merle_travis`),
`bill_monroe` (two books and a web list, 515 entries: nos. 1–117 with A–E takes, Monroe Brothers, Victor and Columbia, and 1–109 Decca, so numbers repeat; the first book prints 117 three times and has no 84A or 95A;
the last T field is the vocal parts, Decca only; CK 52478 is grouped with C2K 52478 in the CDs view; no dealer sheets, but deaddisc.com agrees on all CD positions; compared with the ibiblio
session list `https://www.ibiblio.org/hillwilliam/BGdiscography/sessions/BillMonroeSessions.php`, which has other bluegrass artists too; nos. W001–W229, 1959–1979, are from that list, joined by master number to its album records (`?v=fullrecord&albumid=N`), with CD positions from photos of the CD cases;
Peter owns BCD 15529 and BCD 15606 without the booklets, so do not ask for photos of them; built from `everly_brothers`),
`roy_acuff` (one booklet, 57 entries: Capitol, Decca and MGM only; no CD positions in the booklet, so they are from the Bear Family web page, which leaves out the first track of each disc;
"T 617/T 1870" and "E 3707/E 4044" are split into two LPs; built from `flatt_and_scruggs`),
`marty_robbins` (a web list, 96 entries: only the 97 tracks of *Under Western Skies* BCD 15646, not all recordings; data and numbers from Praguefrank, so numbers have gaps; CD positions from photos of the CD cases, songwriters
from MusicBrainz; `side()` joins three misprinted numbers; Peter owns the set without the booklet, so do not ask for photos of it; built from `flatt_and_scruggs`),
`louvin_brothers` (a web list, 249 entries: all 220 tracks of *Close Harmony* BCD 15561 and 28 radio titles; data and numbers from Praguefrank, radio titles with five digits, no. 162A added; CD positions from photos of the CD cases;
songwriters from MusicBrainz, Wikipedia and other pages here, many blank; Peter owns the set without the booklet, so do not ask for photos of it; built from `marty_robbins`),
`ernest_tubb` (four books and a CD booklet, 698 entries: nos. 001–211, then 025–270 over two books, then 001–180, so numbers repeat; the booklet of *Almost To Tulsa* BCD 15946, instrumentals by the Texas Troubadours, has nos. 1–35, of which 5–24 were already on the page and only got the CD position, from the dealer sheet; nos. 001–024 of the second book repeat 188–211 of the first and are entered once, with E notes; the second and third books
have no CD positions, so they are from MusicBrainz; World transcription numbers are in the LP field, and only the discs are in the Albums view; `side()` joins "DL7 4046" and "DL 74046"; D1–D12, BCD 15853 disc 8 tracks 17–28, are demos not in the book's discography (Peter checked), with titles from the CD case;
built from `george_jones`),
`carter_family` (a web list, 319 entries: all 307 tracks of *In The Shadow Of Clinch Mountain* BCD 15865; data and numbers from Praguefrank, with A numbers for alternates, R1–R16 for a 1936 radio transcription and C1–C19 for disc 12 added; CD positions from photos of the CD cases;
78 numbers completed from honkingduck.com, and wrong ones corrected with the printed value in an E note; songwriters from MusicBrainz and deaddisc.com, which has surnames only; Peter owns the set without the booklet, so do not ask for photos of it; built from `louvin_brothers`),
`jimmie_rodgers` (a web list, 183 entries: all tracks of the eight Rounder CDs 1056–1063, from photos of the CD cases, and of *The Singing Brakeman* BCD 15540, from MusicBrainz; all 126 Rounder tracks compared with photos of the booklets, whose differences are in E notes and whose writers were added; data and numbers from Praguefrank, with letters added for other takes, F1 for the film
soundtrack and P1 for the puzzle record; releases completed from the same source's lists of singles, EPs and albums and from honkingduck.com; wrong numbers corrected with the printed value in an E note; built from `louvin_brothers`),
`merle_haggard` (three books, 484 entries: nos. 1–464 with letters and one 000, running on from the first book to the second; the third book prints the second's discography again, so its entries are entered once;
CD positions of BCD 15744 and BCD 15740 are from MusicBrainz, the others are in the books and agree with the dealer sheets; BCD 15740 is a single CD, so its positions have no disc number; sessions by the band have "The Strangers" in the second S field;
"Cap" and "ST" added to numbers; built from `ernest_tubb`),
`charley_pride` (a web list, 480 entries: Praguefrank's part 1 up to 1986, nos. 001–424; the 1986 Brook Benton tribute and the recordings after RCA, from 1987 on, were removed at Peter's request, do not add them again; with five-digit numbers for live shows and "(2)" added to two numbers used twice; releases completed from part 2; the photos are cases and credits of
three BGO two-CD sets, which give CD positions and songwriters' surnames for twelve LPs but no session data; other CD positions from part 2 and MusicBrainz; other songwriters from MusicBrainz and Wikipedia, 57 blank; CD numbers are written "BGOCD 1185: 1/3";
built from `jimmie_rodgers`),
`buck_owens` (three books, 621 entries: nos. 1–587 with letters, running on from book to book; nos. 127, 128 and 340 are in two books and are entered once; dealer sheets agree on CD positions except nos. 38A and 127;
sessions by the band have "The Buckaroos" in the second S field;
CD positions may be ranges, "BCD 16855-7/13-21"; "Cap" added to numbers; built from `merle_haggard`),
`loretta_lynn` (web sources only, no photos, 615 entries: Praguefrank's part 1, nos. 001–622, 1960–1987; Peter asked for the main recording career only, so later recordings and live recordings are left out; releases completed from part 2; songwriters mostly from
Wikipedia's album pages, 32 blank; CD positions of the three-CD set MCAD3-11070 from MusicBrainz and of the 1964–1965 Tubb duets from `ernest_tubb`; X1 is an LP title missing from the sessions; most other CDs left out; built from `charley_pride`),
`kitty_wells` (web sources only, no photos, 526 entries; compared with Mike Taylor's list on jazzdiscography.com, which gave X1–X6 and 14 songwriters, differences in E notes: Praguefrank's part 1, nos. 001–512 with 157a–157h, 1949–1976; main recording career only, so recordings from 1979 on, radio shows and most reissues are left out; releases completed from part 2; CD positions of
BCD 15638 from MusicBrainz; songwriters from Wikipedia, MusicBrainz and Deezer, 104 blank; nos. 389 and 421 kept apart in Songs A–Z by `songKey()`; built from `loretta_lynn`),
`roger_miller` (two single-CD booklets and a web list, 312 entries: nos. 1–17, Starday and Decca, BCD 16760, and 1–21, RCA Victor, BCD 15477, so numbers repeat; from 1964 on nos. 039–318 of Praguefrank's list, with 131 twice and five-digit numbers for demos; X1–X4 are duets of 1958
from the Johnny Paycheck and Justin Tubb lists, X5 an LP title missing from the sessions; the 1985 re-recordings, nos. 287–308, and live recordings are left out; the LP numbers of RCA nos. 7 and 11 are corrected with E notes; CD positions, also of three Mercury sets, from MusicBrainz; songwriters
from Wikipedia, Deezer and sessiondays.com, 43 blank; built from `kitty_wells`),
`hank_snow` (web sources only, no photos, 546 entries: the three *Singing Ranger* sets BCD 15426, 15476 and 15502 as Peter asked, so Volume 4 and the recordings before 1949 are left out; data and numbers from Praguefrank, nos. 099–618, then only the later titles that are on Volume 3;
000 and five-digit numbers are the list's own; `*` ties a master number to a release; releases completed and corrected from part 2, with E notes; CD positions from MusicBrainz; which of two versions is on nos. 140, 330, 398 and 425 is inferred;
`side()` joins 20-4xxx/5xxx with 47-; songwriters from Deezer, Wikipedia, MusicBrainz and other pages here, 132 blank; built from `roger_miller`),
`jerry_reed` (a web list and four BGO booklets, 484 entries: Praguefrank's nos. 001–477, 1955–1986; Peter asked for the main recording career only, so later recordings, the 1984 re-recordings (nos. 437–448) and TV shows are left out; the photos are cases and credits of four
BGO two-CD sets, which give CD positions and songwriters' surnames for sixteen LPs but no session data; other CD positions from MusicBrainz; other songwriters from Deezer, Wikipedia and other pages here, 114 blank; releases completed and corrected from part 2, with E notes;
061a, B01 and B02 are numbers added here; Ralph Gallant is Larrie Londin; CD numbers are written "BGOCD 1267: 1/2"; built from `hank_snow`),
`speedy_west_jimmy_bryant` (web sources only, no photos, 88 entries: Capitol recordings only, as Peter asked, 1950–1962; data and numbers, 001–075 and 088–099, from Praguefrank's Speedy West list, compared with the Jimmy Bryant list; 063A added; recordings for other companies, transcriptions
and sessions for other artists are left out; CD positions of BCD 15956 from the Bear Family web page, others from the dealer sheet of BCD 17335 and MusicBrainz; songwriters from MusicBrainz, Deezer and 45worlds; Peter no longer has BCD 15956, so do not ask for photos of it; built from `jerry_reed`),
`webb_pierce` (web sources only, no photos, 507 entries: Praguefrank's nos. 001–502, 1949–1973; Peter asked for the main recording career only, so recordings from 1975 on are left out, as are most compilations; nos. 110 and 111 repeat 071 and 073 and are entered once; "(2)" added to 265, used twice; X1 is from Praguefrank's Red Sovine list; releases completed and corrected from part 2, with E notes;
CD positions of BCD 15522 and 16790 from Peter's digital tracks (`~/claude/itunes/Library.xml`), of AMB 70116, ADDCD 3026 and KKCD 16 from MusicBrainz; BCD 16790 track 18 is on no. 121 because its sound matched neither version on BCD 15522; songwriters from Wikipedia, Deezer, MusicBrainz and other pages here, 167 blank; `songKey()` keeps nos. 278 and 384 apart;
Peter owns BCD 15522 without the booklet, so do not ask for photos of it; built from `kitty_wells`),
`bob_dylan_nashville` (web sources only, no photos, 331 entries, one per take: only sessions in Nashville, 1966–1970, with studio hours, as Peter asked; no others there up to 1979; data from Krogsgaard (punkhart.com) and Björner (bobserve.com), takes and CD positions of 1966 from MusicBrainz's track list of the 18-CD *Cutting Edge*;
running numbers added; B records hold the hours and the titles recorded in them, shown in the sessions and the Hours view; hours after a role are those of the player; the last T field is the take; CD sets have short names, with catalogue numbers in the A records; digital 1969 set mostly not tied to takes, as its take numbers do not agree; built from `webb_pierce`),
`jean_shepard` (web sources only, no photos, 153 entries: only the period of *The Melody Ranch Girl* BCD 15905, 1952–1964, as Peter asked; data and numbers, 001–151 and 12801, from Praguefrank; the 151 CD positions are in session order and agree in MusicBrainz and on the Bear Family web page;
X1 is a radio recording on CMF-021D, whose booklet is on archive.org and gave writers and dates; releases corrected from the singles, EP and LP parts of the list, with E notes; most other CDs and Cowgirlboy LP 5108 left out; "Cap" added to single numbers; songwriters from 45cat
(blocks curl, but WebSearch limited to www.45cat.com quotes its track list of a CD set, two or three titles at a time), Wikipedia, Deezer and MusicBrainz, 2 blank; built from `hank_snow`).
On GitHub: `pkeane/discographies` (public), served by GitHub Pages from `main` at https://pkeane.github.io/discographies/. The photos in `*/images/` are in `.gitignore`: local only, never commit them.
Commit and push after adding an artist. Add new artists to the "Done" line
and to `index.html` in this folder (static page, one link per artist, sorted by last name).

`about/index.html` is a static text page: what the site is, sources, how it was made. The main page has only four links under the title: About, Credits, Session Musicians, Studios.

`credits/index.html` names the people who compiled the discographies, by person and by artist. Both lists are built from its data block.
For each new artist add an A line and one B line per book, with the names as printed (title page of the discography, or "Discography" in the book's
credits; not the author of the biography). Add other forms of a person's name to `ALIAS` there. If the photos do not show the names, ask Peter.

`musicians/index.html` and `studios/index.html` combine the sessions of all discographies: about 100 musicians and 25 studios (more with ties), each with its sessions by date and links to them.
Both are written by `python3 tools/build_combined.py` from the data blocks (`tools/extract.py`, `tools/combine.py`), the page template `tools/combined.html`, and two files kept by hand:
`tools/people.txt` (printed forms of each name) and `tools/studios.txt` (parts of the printed place). Never edit the two pages directly. Run the script after any change to a discography,
as the links use the position of a session on its page. For a new artist, first add the new printed forms: `python3 tools/combine.py` shows the ranking, the same session on two pages, and places not used.
Decided by Peter: musicians on 3 or more discographies, own page not counted except for Chet Atkins, Jerry Reed, Merle Travis, Speedy West and Jimmy Bryant; backing singers left out, groups listed separately; players below the cutoff that Peter names go in `ALSO` in `build_combined.py` ("Also of interest"), and studios in `ALSO_STUDIOS`; possible credits
listed but not counted; a session on two pages counted once; one entry per studio address; Jerry Hubbard is Jerry Reed;
the Johnny Johnson with Bill Monroe in 1973 is not the one with Ernest Tubb and Flatt & Scruggs.

When Peter names a new artist, the photos are in `<artist>/images/`. Do the whole process below without asking for a plan review.

Every artist folder also has `<artist>.json`, linked at the top of the page: a copy of the data block with named fields, for download. Run `python3 tools/export_json.py`
after any change to a data block (it turns each file back into the block and compares) and commit the JSON with the page; never edit it directly. The data blocks stay the source:
Peter wants the format simple, so no parsing of dates, times or signs. L records at the end of a block (`L|DL, DXS|Decca LP`) say what the start of a release number stands for;
only from the page's Notes, another page here or a named source, and rare ones without a source are left out. The pages ignore L records. For a new artist: L records, the
download link in the header, and an entry in `EXTRA` in the script if the last T field is used.

## Process

1. **Read the photos.** They are about 4 MB each. Make 2000px copies in the scratchpad (`sips -Z 2000 in.JPG --out out.JPG`)
   and Read every one. Never modify `images/`. Expect duplicate shots, pages split across two photos, and several books per artist.
2. **Zoom where needed.** Crop from the full-size originals for curved pages, small print and anything ambiguous.
   Pillow is not installed system-wide: use a venv in the scratchpad, and `ImageOps.exif_transpose` before cropping.
   On tilted pages the release columns do not line up with the titles. Match them by order and by the slope of the
   heading line, not by height in the photo.
3. **Pick a template.** Copy the page that is the closest fit (the Done list says what is special about each; `flatt_and_scruggs` for one book,
   `george_jones` or `everly_brothers` for several, are more recent than the three below), then replace the title, meta description, header text,
   data block, `ALIAS`, `label()` and Notes view.
   - `red_simpson`: one book, one CD set, `disc/track` in the last field.
   - `johnny_cash`: also handles part headings, two master numbers, EPs, several CD sets, repeated entry numbers, blank writers.
     Use this one if unsure.
   - `hank_williams`: no entry numbers in the book (running numbers added), one Albums view for LPs and CDs, and B records
     for radio shows within one session.
4. **Transcribe** into the data block (format below).
5. **Look up album titles** if the book gives only numbers. Record the source of each in Notes. If none is confirmed, show the number alone.
6. **Run the checks** (below), then look at the page.
7. **Report**: what was covered, what was checked and how, probable misprints, titles not found, what was not verified.

If Peter adds photos to an artist that is already done, see what they are first. If they are another book, add its entries to the existing page
as a new H part, and update the header text, Notes, `index.html`, `credits/index.html` and the artist's item in the Done line.

## Tools and working rules

`tools/` has the scripts used for each artist. OUT is a folder in the scratchpad; photos.py and crop.py need Pillow (venv).

- `photos.py OUT <artist>/images/*.JPG`: upright 2000px and full-size copies. `crop.py OUT 3968:x0,y0,x1,y1`: close-ups, in percent.
- `python3 -I text.py page.html`: a saved web page as plain text.
- `render.sh <artist> OUT`: all views as HTML and screenshots, then `check_page.py` (broken links, "undefined", people, grouped songs).
- For each artist, also write a script that builds the data block from a compact transcription and runs the data checks, and one that makes the
  page from the template by text replacements, each asserting that the old text occurs exactly once.
- Data checks, album titles and web comparisons change with each book, so there is no shared script for them.
- Commit with files staged by name, never `git add -A`: photos have been staged by mistake that way. After pushing, compare the live page with the local file.
- Some books have photos of contracts with Social Security numbers and home addresses. Never transcribe or mention them.
- Bash here is version 3.2: use quoted heredocs (`<<'EOF'`).

No open items. Closed by Peter, do not raise again: dates and personnel of Sons of the Pioneers nos. 1–151; clearer photos of the
*Wagons West* discography pages; the Everly Brothers *Classic* disc 3 radio shows and demos (the book has no discographical data after page 37).

## Data format

Plain text in `<script type="text/plain" id="data">`, one record per line, fields separated by `|`.
The comment above the block in each page is the reference for that page. Johnny Cash version:

    H|heading|short label                                    starts a part (optional)
    S|date|times or session number|studio, place|producer(s)
    P|Name: role/role; Name: role
    O|overdub session heading|overdub personnel
    T|number|masters|title|writers|45s and EPs|LPs|CDs
    N|note printed in the book
    E|note added by the editor (Claude)
    A|LP or CD number|album title                            (end of file)
    L|start of a release number, ...|label (and kind)        (end of file; for the JSON file)

- Several values in one field: separate with `; `. Writers: separate with ` - `.
- `red_simpson` has no H record; its page shows CD positions without the number of the set.
- N and E lines go right after the track or session they refer to. E notes are also listed in the Notes view automatically,
  linked to the track before them, so an E line must follow a T line in the same session.
- Write uncertain credits as printed: `poss. Name: role`, `Name: role?`. The People view marks them "possible".
- Unissued items: keep the book's wording (`unissued`, `unissued/lost`). The code tests for those words.

## Transcription rules

- Follow the book's spelling, including variants and likely errors. Change capitals to upper and lower case and fix obvious spacing only.
- Do not silently correct misprints. Keep the printed value and add an E note with the evidence.
  Exception: Red Simpson no. 107 shows the corrected 45 number, with an E note giving the printed one.
- Keep asterisks on titles and in personnel; they tie titles to notes and overdubs.
- Blank writer or release in the book: leave the field blank.
- Leave out what the other pages do not have, such as track timings.
- Nothing goes in from memory. Facts come from the book or from a named, linked source.
- Merging name variants in the People view is an assumption. List every merge in `ALIAS`; the Notes view prints it.

## Checks

Write a short script for these. Each has either found a book misprint or confirmed the transcription.

- Every record has the right number of fields.
- Entry numbers: list gaps and repeats.
- Singles: list any that do not have two titles. Most exceptions are real (other side is by someone else or outside the period);
  some are misprints (Cash: Sun 331 and Sun 355).
- Albums: count tracks per LP. 11 or 12 is usual for LPs of this period; an odd count means check the photo.
- Master numbers: list places where they do not run in order.
- CD positions: list repeats and gaps, and compare with an independent track list if there is one
  (Wikipedia raw text: `https://en.wikipedia.org/w/index.php?action=raw&title=...`).
- Page: render each view with `tools/render.sh`, which uses headless Chrome (`--headless=new --dump-dom "file://...#sessions"`), then check that no
  internal link is broken and that "undefined" does not appear in the `<main>` output. Read through the Songs and People lists for bad grouping.
- Take screenshots at about 1100px and 500px wide. Screenshots of deep links (`#sessions/s60`) come out blank in headless Chrome;
  that is the tool, not the page. To check a particular row, look in the `.dom` file
  (a pre-filled search box does not work: the page clears it on load).

Run fetches and renders in parallel.

## Sources for album titles

- bsnpubs.com: label discographies. Columbia LPs by number: `https://www.bsnpubs.com/columbia/columbia12/columbia1200.html` (1300, 1400, ...).
- bsnpubs.com RCA: PDFs by number range, plus Camden and others, listed at `https://www.bsnpubs.com/rca/rca/`. Needs a browser User-Agent; read with `pdftotext -layout`.
- bsnpubs.com Capitol LPs 600-2999, with track lists: `https://mail.bsnpubs.com/capitol/previews/600-2999.pdf` (read with `pdftotext -layout`).
- 45worlds: `https://mail.45worlds.com/vinyl/album/<number>`. curl gets nothing back; the pages show up in WebSearch results.
- Bear Family dealer sheets: `https://www.bear-family.de/dealer_pdf/bcd<number>_e.pdf` (read with `pdftotext -layout`). Track lists by disc,
  titles separated by bullets; a good check of CD positions. Not tried for every set.
- bear-family.com: Bear Family LPs (BFX) and CDs (BCD). The product pages also have track lists, useful for checking CD positions
  (long titles are split over two lines there, which shifts the numbers).
- bsnpubs.com Harmony: `https://www.bsnpubs.com/columbia/harmony/harmony7300.html` (7000, 7100, ... 7500, 9500).
- Praguefrank's country discographies (`countrydiscoghraphy2.blogspot.com`, `countrydiscography.blogspot.com`): master numbers, singles and
  album track lists. Often uses the Bear Family book as a source, so agreement is not independent.
  To find an artist's page, use the blog search: `http://countrydiscoghraphy2.blogspot.com/search?q=%22ray+price%22`.
- bsnpubs.com also has Starday (`/starday/stardaystory.html`), Musicor (`/ua/musicorstory.html`) and United Artists (`/ua/uamain3000-6000.pdf`), with track lists.
- microgroove.jp: Mercury and Wing LPs by number: `https://microgroove.jp/mercury/20600-20699.shtml`, `Wing-12100.shtml`.
- MusicBrainz: track lists of CD sets by disc, as JSON: `https://musicbrainz.org/ws/2/release/<id>?inc=recordings&fmt=json`.
- Wikipedia: artist and label discographies.
- Deezer: album pages (`https://www.deezer.com/en/album/<id>`; ids from `https://api.deezer.com/artist/<id>/albums`) have composer credits in the page data (`SNG_CONTRIBUTORS`). Some credits are of other songs with the same title, so use them last.
- bsnpubs.com Warner Bros.: `https://www.bsnpubs.com/warner/warner/warner1200.html` (1200, 1400, 1600, 1800); Cadence: `/cadence/cadence.html`. A full browser User-Agent and an Accept header are needed.
- jazzdiscography.com: Hank Williams sessions with all issues (`curl --http1.1`).
- If the source is an ordinary book, search for a distinctive phrase from it: its text may be online, which identifies the book
  and allows a line-by-line check of the transcription. Worked for Hank Williams.

## Page

The header starts with a link back to the main page (`../index.html`).
On screens up to 760px wide this link is moved below the header text by CSS, as Chrome on the iPhone covered it with the address bar.
Views: Sessions, Singles, Albums, CDs, Songs A–Z, People, Notes. All are built from the data block by the script at the bottom of the page.
The Notes view must state: the books and pages used, period covered, what the book excludes, outside sources with links,
how to read an entry, name merges, and discrepancies.
