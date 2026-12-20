<p align="center"><img src="branding/kacmander-icon-256.png" width="160" alt="kacmander icon"></p>

# kacmander

A text-mode dual-panel file manager, forked from
[GNU Midnight Commander](https://midnight-commander.org/) and restyled in the
colours of [kacmar.online](https://kacmar.online) and the tucniaK Linux
distribution.

## Why this exists

I grew up with Norton Commander, Volkov Commander and DOS Navigator. For me
those were the best file managers you could get on a PC, and years later I
still come back to the same two-panel layout. Every time I install a new
Linux distribution, the first thing I install is Midnight Commander.

I would never dare to write a file manager like this from scratch. Norton
Commander has been around for decades, and Midnight Commander has been
developed and polished for a long time by people who know this area much
better than I do. So this project does not try to replace them. It is simply
my own copy, with my own name and colours, and with a package that installs
with one command on Debian.

## What is different from upstream

- Name, logo and colour skin.
- English user-facing texts (the upstream project already uses English as
  its main language, so this only touches the few strings that differ).
- Packaging for a private Debian apt repository, so that
  `sudo apt install kacmander` works on any Debian system that has the
  repository configured.

Everything else is upstream Midnight Commander. Its features, bugs and
behaviour are the same unless this README says otherwise.

## Licence and attribution

kacmander is based on GNU Midnight Commander and is distributed under the
same licence: the GNU General Public License, version 3 (see `COPYING`).
The original copyright notices and author credits are kept in every file
where they were. Changes made in this fork are noted in `ChangeLog`.

Original project: <https://midnight-commander.org/>
Upstream source: <https://github.com/MidnightCommander/mc>

This project is not affiliated with or endorsed by the Midnight Commander
developers.

## Install (Debian, amd64)

```bash
sudo curl -fsSL -o /usr/share/keyrings/kacmander.gpg https://matusfm.github.io/kacmander-apt/kacmander.gpg && sudo curl -fsSL -o /etc/apt/sources.list.d/kacmander.sources https://matusfm.github.io/kacmander-apt/kacmander.sources
```

```bash
sudo apt update && sudo apt install kacmander
```

Updates come with the normal `sudo apt update && sudo apt upgrade`. The repository itself lives at <https://github.com/matusfm/kacmander-apt>.

## Install (Ubuntu 24.04, Fedora)

Download the package for your system from the
[releases page](https://github.com/matusfm/kacmander/releases) and install it:

```bash
sudo apt install ./kacmander_4.8.33-3_ubuntu2404_amd64.deb
```

```bash
sudo dnf install ./kacmander-4.8.33-3.fc45.x86_64.rpm
```

These packages are built from the tagged source with the scripts in
[`packaging/`](packaging/README.md). They are not in an apt or dnf repository.

## Install (macOS, Homebrew)

```bash
brew install matusfm/kacmander/kacmander
```

The formula builds from the tagged source and installs `kacmander`, `kacmanderedit`, `kacmanderview` and `kacmanderdiff`. It does not replace the `midnight-commander` formula.

## Building from source

The build is the same as upstream. Dependencies and build steps are described
in the upstream `INSTALL` file. In short:

```bash
./autogen.sh
./configure
make
sudo make install
```

## Language

The interface is in English. A Slovak translation comes from the upstream
Midnight Commander catalogue (`po/sk.po`, GPL-3.0) and is installed as
`/usr/share/locale/sk/LC_MESSAGES/kacmander.mo`. It is used only when the
locale is Slovak (for example `LANG=sk_SK.UTF-8`, with that locale generated on
the system). Other translations are not included yet.

## Status

Released as 4.8.33-3. Binary packages are on the
[GitHub releases page](https://github.com/matusfm/kacmander/releases) for
Debian (also in the apt repository), Ubuntu 24.04 and Fedora 45. The Homebrew
formula is tested on macOS; Linux Homebrew has not been tested.
