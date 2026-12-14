# Profile images

The images in `../assets` are generated. Do not edit them by hand.

## Update the profile

1. Edit `profile.json`:
   - `availability`: the chip in the header and the HEAD label on the career graph. Set it to `null` to hide it.
   - `roles`: up to three lines that type out in the header.
   - `highlight`, `metrics`, `principles`, `location`: the header tiles. The CGPA tile reads the metric whose label starts with "CGPA".
   - `career_graph`: one branch per project. `lane` -1 draws above main, 1 below; `from` and `to` are positions 0–6 along main. Give the newest release a `tag`.
   - `orbit`, `testing`: the toolbox rings (up to three) and testing chips.
   - `projects.*.status`: the status pill on each project card.
2. Run `python3 tools/build_assets.py` from the repository root (needs `pip install pillow`).
3. Check the changed SVGs in a browser, then commit them.

To refresh the NPIUB card, replace `images/npiub-home.webp` (desktop, 16:10) and `images/npiub-mobile.webp` (phone, portrait) and rebuild.

## Notes

- Animations are ambient only (pulse, typing, rotating rings, rotating principles). Every element is readable without animation, and `prefers-reduced-motion` turns them off.
- Each section has dark and light versions, chosen with `<picture>` in the README.
- Brand icon paths in `icons.json` come from [Simple Icons](https://simpleicons.org/) (CC0).
