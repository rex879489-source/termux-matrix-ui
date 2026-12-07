# Termux Matrix UI — APT package

This project builds a real `.deb` package for Termux and publishes an APT repository using GitHub Pages.

## Important: one-time repository setup

`pkg install` only searches repositories configured in the user's Termux. Since this is a third-party package, users must add this project's repository once.

After enabling GitHub Pages (see below) and pushing the project to `main`, users run:

```bash
pkg install git -y
git clone https://github.com/rex879489-source/termux-matrix-ui.git
cd termux-matrix-ui
bash setup-repo.sh
```

Then install the package:

```bash
pkg install termux-matrix-ui
```

Launch it any time:

```bash
termux-matrix-ui
```

Future updates are installed with:

```bash
pkg update && pkg upgrade termux-matrix-ui
```

## Publish the APT repository

1. Push these project files to `https://github.com/rex879489-source/termux-matrix-ui`.
2. In GitHub, open **Settings → Pages**.
3. Set **Build and deployment → Source** to **GitHub Actions**.
4. Open **Actions** and allow workflows if prompted.
5. Push to `main` or run **Build and publish Termux APT repository** manually.
6. Wait for the workflow to finish successfully. GitHub Pages will serve the APT repository at:
   `https://rex879489-source.github.io/termux-matrix-ui`

The included workflow builds the `.deb`, creates the APT `Packages` index, and deploys the repository.

## Build locally

On a Debian/Ubuntu build machine with `dpkg-deb` installed:

```bash
./build-package.sh
```

Output: `dist/termux-matrix-ui_1.0.0_all.deb`

## Security note

This starter repository uses `[trusted=yes]` to make the initial unsigned APT repository straightforward to publish. APT therefore does not authenticate package signatures. For a public production repository, configure an APT signing key and publish signed `Release` metadata; do not treat this starter configuration as a secure supply-chain setup.

## Requirements

- Termux
- Python package (`pkg install python`)
- Git only for the initial repository setup

## Uninstall

```bash
pkg uninstall termux-matrix-ui
```
