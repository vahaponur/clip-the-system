# Clip the System

The source of [clipthesystem.com](https://clipthesystem.com), a catalog of free music plugins. Everything to publish is in `site/`. One file in `plugins/` is one plugin.

## Add a plugin

1. Put a screenshot (PNG or WebP) in `site/assets/img/`.
2. Copy `plugins/_template.json` to `plugins/its-name.json` and fill it in. The file name becomes the address: `/plugins/its-name/`.
   Describe only the systems it really runs on. Leave `release` as `null`.
3. Run `python3 build.py --refresh`.

That writes its catalog card, its own page and, if it has a release, its install guide. The build stops with a message if a field or picture is missing.

## Releases

`--refresh` asks GitHub for the newest full release of every plugin and saves version, links, sizes and checksums. Drafts and pre-releases are ignored.
A release file counts when its name contains `macOS`, `Windows` or `Linux` and ends in zip, tar.gz, dmg, pkg, exe or msi.
Between builds, pages also ask GitHub themselves, so a new release shows up without a rebuild. If GitHub cannot be reached, the saved links stay.

## Good to know

- The filters come from the `kind` values in use. A search field appears from 9 plugins on, and the front page shows 9 and links to the rest.
- The demo on the front page is an example. Its recordings are in `site/assets/audio/`, its text in `build.py`.
- Every push to `main` publishes `site/` (`.github/workflows/publish.yml`).
- Preview: `python3 -m http.server 8123 --directory site`
- Font: Archivo, SIL Open Font License (`site/assets/archivo-OFL.txt`).
