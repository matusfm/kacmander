#!/bin/sh
set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq build-essential autoconf automake libtool gettext pkgconf libglib2.0-dev libssh2-1-dev libncursesw5-dev libslang2-dev libgpm-dev libexpat1-dev libzstd-dev libssl-dev debhelper devscripts fakeroot dh-autoreconf >/dev/null
mkdir -p /work && tar -xzf /src/kacmander-src.tgz -C /work
cd /work && dpkg-buildpackage -us -uc -b > /out/build.log 2>&1
cp /work/../kacmander_*.deb /out/ 2>/dev/null || cp /kacmander_*.deb /out/ 2>/dev/null || true
echo BUILD_DONE
