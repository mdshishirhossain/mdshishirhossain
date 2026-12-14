# Profile images

The images in `../assets` are generated. Do not edit them by hand.

The profile is laid out like a product launch page: a hero, **Specs** (numbers),
**Products** (shipped work), **Release notes** (career), **Integrations** (stack),
a **Release checklist** (how I work) and a closing call to action.

## Update the profile

1. Edit `profile.json`:
   - `name`, `headline`, `pitch`, `stack_line`: the hero text. `headline` is also used in the hero's alt text.
   - `announcement`: the pill above the name (`tag` and `text`).
   - `availability_short`: the hero's second button. `availability`: the pill in the closing section.
   - `hero_chips`: the three floating chips around the screenshot. `color` is one of `a1`, `a2`, `a3`, `rose`, `indigo`, `amber`.
   - `specs`: the four numbers. Keep a real `source` for each.
   - `products`: the three product cards (`kicker`, `name`, `status`, `summary`, `tech`; the flagship also has `features`). Summaries on the small cards must fit in two lines; the build stops if they do not.
   - `releases`, `next`: the release notes, newest first. Add a release at the top and bump the version.
   - `stack`: integration rows, strongest evidence first. An item with `null` as its icon gets a check mark.
   - `checklist`: the four checklist cards.
   - `cta`: the two lines of the closing headline. `portfolio`: the URL on its button.
2. Run `python3 tools/build_assets.py` from the repository root (needs `pip install pillow`).
3. Check the changed SVGs in a browser, then commit them.

To refresh the screenshots, replace `images/npiub-home.webp` (desktop, 16:10) and `images/npiub-mobile.webp` (phone, portrait) and rebuild.

## Notes

- Layout code measures text with the Inter font when it is installed, and adds slack for system fonts. Text that would not fit stops the build with an error instead of overflowing.
- Animations are ambient only (light beam, border light, floating chips, pulse, moving bus). Every element is readable without animation, and `prefers-reduced-motion` turns them off.
- Each image has dark and light versions, chosen with `<picture>` in the README.
- Brand icon paths in `icons.json` come from [Simple Icons](https://simpleicons.org/) (CC0).
