Name:           tpm2-tools
Version:        5.7
Release:        1%{?dist}
Summary:        A set of utilities for working with TPM 2.0
Summary(ru):    Набор утилит для работы с TPM 2.0

License:        BSD-2-Clause
URL:            https://github.com/tpm2-software/tpm2-tools
Source0:        https://github.com/tpm2-software/tpm2-tools/releases/download/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  curl-devel
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  tpm2-tss-devel

Requires:       curl
Requires:       openssl
Requires:       tpm2-tss

%description
tpm2-tools is a set of command line tools for interacting with TPM 2.0 devices,
including key management, encryption/decryption operations, and integrity
measurement helpers.

%description -l ru
tpm2-tools — набор утилит командной строки для взаимодействия с TPM 2.0,
включающий управление ключами, операции шифрования/расшифровки и вспомогательные
средства проверки целостности.

%prep
%autosetup -p1

%build
# RU: Совместимость: объявление BN_bn2binpad для некоторых сборочных окружений.
# EN: Compatibility: declare BN_bn2binpad for some build environments.
sed -i "/compatibility/a extern int BN_bn2binpad(const BIGNUM *a, unsigned char *to, int tolen);" lib/tpm2_openssl.c

%configure \
    --disable-static

%make_build

%install
%make_install

%files
%{_bindir}/*
%{_mandir}/man1/*
%{_datadir}/bash-completion/*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 5.7-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
