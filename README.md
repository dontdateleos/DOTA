# Thinkswim

The website for Thinkswim, the independent app studio in Brisbane behind **Print Run**, **Uptempo** and **Dot Points**.

Live at https://thinkswim.com.au, served by GitHub Pages from `main`. Plain files, no build step.

- `index.html`: the landing page. Its three patterns are the doors: the blue check opens `studio.html`, the black fan opens `print-run.html`, the orange contours open `uptempo.html`
- `printrun-support.html`, `printrun-privacy.html`, `uptempo-support.html`, `uptempo-privacy.html`, `dotpoints-support.html`, `dotpoints-privacy.html`: the pages linked from the App Store (same addresses as before)
- `site.css`, `site.js`: the look, and the motion (rippling check, opening fan, drifting contours, page-to-page transitions)
- `assets/`: logo, fonts, app screens and demo videos

The previous Piñata site is kept on the `pinata-archive` branch.

Decided 24 December 2026:

- App pages (`<body class="v2">`) open with a short pattern and the app on its edge. simple complex's dots are its own blue; Print Run's fan stays black. The front page's patterns stay black, so the colour is found on the way in.
- One big moment for the heads per page: three sharing an idea on Studio, four in the mode colours on simple complex, the overlapping row on Print Run.
- `uptempo.html` still has its old layout and screens. The new page waits on the `uptempo-new-look` branch until the new app is out; it needs a new demo video too.

Decided 24 December 2026 (app pages v3, branch `app-pages-head`): on an app page the app's head looks over
the top of the phone, and that is the page's one big head moment. simple complex uses the bob head in yellow
there, by the owner's choice, not the tall yellow one from the logo row.

Decided 24 December 2026 (Studio v2, branch `studio-heads-over-line`): the Studio page opens on the statement
with the five heads looking over a line, then house rules and the apps as ruled rows. The owner chose this
knowing it puts the five-head row on a second page; the wordmark still sits under the heads only on the front
page. The crest is not on this version of the page.

Decided 24 December 2026: simple complex is renamed Blocked Out. On the App Store it is "Blocked Out: Focus Day
Planner" with the subtitle "Time blocking, tasks & modes"; on the site it is just Blocked Out, at
`blocked-out.html`. `simple-complex.html` stays as a redirect so old links keep working. File names in `assets/`
(sc-*, simplecomplex-*) keep their old names.

Decided 24 December 2026: new app icons. Blocked Out is four tiles, two squares and two quarter-rounds. Uptempo
is four tiles of curved lanes. Both are flat cream on black like the Print Run fan. The page patterns are
unchanged: Blocked Out keeps the dots and Uptempo keeps the contour lines.

Decided 24 December 2026 (later the same day, replacing the two notes above): the app that was simple complex,
then Blocked Out, is now Dot Points. On the App Store it is "Dot Points: Focus Day Planner" with the subtitle
"Time blocking, tasks & modes"; on the site it is Dot Points, at `dot-points.html`, and both old addresses
redirect there. Its icon is the fan, five rounded petals. Uptempo's icon is the four tiles, two squares and two
quarter-rounds, for training blocks. The page patterns are unchanged: dots for Dot Points, contour lines for Uptempo.

Decided 24 December 2026: each app's name is set in its own lettering, as a drawing, on its page and on its
door on the front page. Print Run: heavy plain letters, as on its opening screen (drawn from Inter ExtraBold).
Uptempo: upright narrow capitals (Archivo). Dot Points: heavy letters with an orange full stop (Schibsted Grotesk).
All three typefaces are under the SIL Open Font License. The studio's own name, headings and text stay in Space
Grotesk. The drawings are inline in the pages; a hidden text copy of the name sits beside each for screen readers
and search.

Decided 24 December 2026: new patterns for two apps. Uptempo: a wall of its icon's tiles, squares and quarter-rounds,
where one rounded tile at a time turns a quarter (it was the contour lines). Dot Points: an even grid of dots with one
orange dot, the full stop from its name, moving from one dot to the next (it was the pulsing dots). Print Run keeps
the rays and Studio the checks. Both new patterns are moved by `site.js` and are still under Reduce Motion.

Decided 24 December 2026: one orange everywhere, the studio's `#FF5A1F`, on the site and in every app.
Words on orange are ink `#0D0D0D`, not white (6.2 to 1 against 3.1); white is only for very large numbers.
Small orange words go on black only; on oat or paper use `#B33407`. Orange leads in Print Run, is the Fuel
tab in Uptempo and the Admin mode in Dot Points; each app keeps its other colours.

Decided 24 December 2026: the order. Uptempo comes first everywhere, as the main app, then Print Run, Dot Points and
Studio (menu, front page, Studio's list, footer). App pages show "Have a look" before "What it does". Studio lists the
apps straight after the introduction. The testers box on an app's page is for that app alone; Studio's has them all, and
Dot Points gets one when it has a public test link.

Decided 24 December 2026: Uptempo has a green, #03D23B, picked to sit with the studio orange (the owner's two
favourite colours). It is for filled shapes with ink on them, never for words or thin lines on the cream: a few
tiles in Uptempo's pattern are green, and the buttons on Uptempo's page are green (`.btn.grn`). The studio's own
accent stays the orange, #FF5A1F.

Decided 25 December 2026: Studio's checks are in two colours, rows of the studio orange and rows of Uptempo's
green (#03D23B), the owner's two favourite colours. The fills are set on each check in the page; `site.js` only
moves them.

Decided 25 December 2026: the studio has two accent colours, the orange #FF5A1F and the green #03D23B, matched in
strength so they sit together. The green is no longer Uptempo's alone: it can go wherever the orange goes, and the
two should appear near each other so neither sits off on its own. Both are for filled shapes with ink on them, never
for small words or thin lines on the cream.

Decided 25 December 2026: small touches of the two accent colours. The rule beside the front-page tagline stays ink (the
two-colour version was tried and taken off the same day); a small two-colour flag sits before "Independent app studio" in the front page's strip; the door
numbers sit on tabs, orange then green; each app's status label has a small square before it (green when the app is
out, orange when it is still coming); and each feature line starts with a short tab, orange then green.

Decided 25 December 2026: the head behind the phone on the Uptempo page is green (#03D23B), to match its button. Characters and
cards on the app pages were tried the same day and left off; that work is parked on the `characters` branch.

Decided 25 December 2026: "What it does" on the app pages is five headlines and nothing else. The small print, symbols and
coloured lines came out because they repeated the captions and made the longest block on each page.

## Analogue touches (31 December 2026)

Six small ones, at the end of `site.css`: paper grain (`assets/grain.webp`), softened ink edges on the big patterns (computers only), printer's marks at the page corners, buttons that press down, pages that slide across like a projector, and catalogue numbers (TS-01 to TS-04). All lettering stays crisp. The slide and the button movement switch off with reduced motion.

## One colour per app (31 Dec 2026)

Uptempo `#03D23B`, Print Run `#FF5A1F`, Dot Points `#FFC21A`. Each app's colour is on its pattern tile beside the name (`.pt`),
its button, the "What it does" block (`.does.col`), the heads on the black closing box (`.testers.blk`), the strip on its support
and legal pages (`.band`) and its link picture (`assets/og-*.png`, 1200 x 630; raise `?v=` when one changes).
The front page keeps its patterns in black. `films-tv-books-games.html` and `tv-time.html` are for people searching, and are not in the menu.

Each app's own pages list only that app's support and legal links in the footer; the Studio and other pages list them all.
The "Help us test" box is on Uptempo and Studio only.
