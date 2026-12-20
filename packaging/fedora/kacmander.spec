Name:           kacmander
Version:        4.8.33
Release:        3%{?dist}
Summary:        Text-mode dual-panel file manager (fork of Midnight Commander)
License:        GPL-3.0-or-later
URL:            https://github.com/matusfm/kacmander
Source0:        kacmander-src.tgz
BuildRequires:  autoconf automake libtool gettext-devel pkgconfig
BuildRequires:  glib2-devel libssh2-devel ncurses-devel slang-devel gpm-devel
BuildRequires:  expat-devel libzstd-devel openssl-devel perl-interpreter

%global __requires_exclude ^/usr/sbin/(perl|python3)$
Requires:       perl-interpreter python3

%description
kacmander is a text-mode dual-panel file manager forked from GNU Midnight Commander.

%prep
%setup -q -c -n kacmander
mkdir -p src-tree

%build
cd %{_builddir}/kacmander
./autogen.sh
./configure --prefix=/usr --sysconfdir=/etc --program-transform-name="s/^mc/kacmander/" --with-screen=ncurses --with-gpm-mouse --disable-nls
sed -i "s/^SUBDIRS = po /SUBDIRS = /" Makefile
make %{?_smp_mflags}

%install
cd %{_builddir}/kacmander
make install DESTDIR=%{buildroot}
cd %{buildroot}%{_bindir} && rm -f mcdiff mcedit mcview && ln -s kacmander kacmanderdiff && ln -s kacmander kacmanderedit && ln -s kacmander kacmanderview

%files
%license COPYING
%{_bindir}/kacmander*
%{_sysconfdir}/kacmander
%{_datadir}/kacmander
%{_libexecdir}/kacmander
%{_mandir}/man1/kacmander*
