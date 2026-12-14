# Profile images

The images in `../assets` are generated. Do not edit them by hand.

## Update the profile

1. Edit `profile.json`:
   - `availability`: the chip in the header and the last stop on the timeline. Set it to `null` to hide both.
   - `roles`: up to three lines that type out in the header.
   - `career_line`: the last four stops on the header's route. Mark the newest with `"live": true`.
   - `metrics`, `journey`, `stack`, `principles`: the other sections.
   - `projects.*.status`: the status pill on each project card.
2. Run `python3 tools/build_assets.py` from the repository root (needs `pip install pillow`).
3. Check the changed SVGs in a browser, then commit them.

To refresh the NPIUB card, replace `images/npiub-home.webp` (desktop, 16:10) and `images/npiub-mobile.webp` (phone, portrait) and rebuild.

## Notes

- Animations are ambient only (pulse, moving dot, typing). Every element is visible without animation, and `prefers-reduced-motion` turns them off.
- Each section has dark and light versions, chosen with `<picture>` in the README.
- Brand icon paths in `icons.json` come from [Simple Icons](https://simpleicons.org/) (CC0).
