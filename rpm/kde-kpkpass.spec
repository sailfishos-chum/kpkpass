%global pkgname kpkpass
%global kde_version 25.08.2
%global kf_version 6.18.0

Name:       kde-kpkpass
Version:    25.08.2
Release:    1%{?dist}
License:    ASL-2.0 and BSD-3-Clause and CC0-1.0 and LGPLv2+
Summary:    library to deal with Apple Wallet pass files
Url:        https://invent.kde.org/pim/%{pkgname}
#Source0:    https://invent.kde.org/pim/%%{pkgname}/-/archive/v%%{version}/%%{pkgname}-v%%{version}.tar.bz2
Source0:    %{name}-%{version}.tar.bz2

Provides:   %{pkgname} = %{version}-%{release}

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: kf6-extra-cmake-modules >= %kf_version
BuildRequires: kf6-rpm-macros
BuildRequires: qt6-qttools-devel

BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(shared-mime-info)

BuildRequires: pkgconfig(Qt6Core)

BuildRequires:  kf6-ki18n-devel
BuildRequires:  kf6-karchive-devel

%description
%{summary}.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       %{pkgname}-devel = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%autosetup -p1 -n %{name}-v%{version}/upstream

%build
%cmake_kf6
%cmake_build

%install
%cmake_install

%files
%license LICENSES/*
%{_kf6_datadir}/qlogging-categories6/*categories
%{_kf6_libdir}/libKPim6PkPass.so.*


%files devel
%{_includedir}/KPim6/KPkPass/
%{_kf6_libdir}/cmake/KPim6PkPass/
%{_kf6_libdir}/libKPim6PkPass.so
