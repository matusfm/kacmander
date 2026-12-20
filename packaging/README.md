# Packaging for other distributions

The Debian package lives in `debian/`. These directories hold the build scripts for the other systems.

Both scripts run inside a container of the target distribution, from a source tarball made with `git archive` (or the tarball from a release tag). Paths assume the tarball is named `kacmander-src.tgz` and the output goes to `out/`.

- `ubuntu/build-deb.sh`: Ubuntu 24.04 (`docker run ubuntu:24.04`). Produces a `.deb` against that release's libraries. Debian packages built on trixie may not install on Ubuntu 24.04.
- `fedora/kacmander.spec` and `fedora/build-rpm.sh`: Fedora (`docker run fedora:latest`). Produces an `.rpm`. The spec adds `perl-interpreter` and `python3` requirements and excludes the auto requires for `/usr/sbin/perl` and `/usr/sbin/python3`, which the package does not use.

Example for Fedora:

```bash
git archive --format=tar.gz -o kacmander-src.tgz HEAD
mkdir -p out
docker run --rm -v "$PWD/packaging/fedora:/src:ro" -v "$PWD/kacmander-src.tgz:/src/kacmander-src.tgz:ro" -v "$PWD/out:/out" -v "$PWD/packaging/fedora/build-rpm.sh:/build.sh:ro" fedora:latest /build.sh
```

Note: the scripts were tested once, on 2026-12-20 on an Ubuntu 24.04 and a Fedora (fc45) container. Only the Debian package is published as an apt repo.
