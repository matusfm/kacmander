#!/bin/sh
set -e
dnf -y -q install rpm-build make gcc tar gzip diffutils findutils perl-interpreter >/dev/null
dnf -y -q builddep --skip-unavailable /src/kacmander.spec >/dev/null 2>&1 || true
mkdir -p /root/rpmbuild/SOURCES /root/rpmbuild/SPECS && cp /src/kacmander-src.tgz /root/rpmbuild/SOURCES/
cp /src/kacmander.spec /root/rpmbuild/SPECS/
rpmbuild -bb /root/rpmbuild/SPECS/kacmander.spec > /out/build.log 2>&1
cp /root/rpmbuild/RPMS/*/kacmander*.rpm /out/
echo BUILD_DONE
