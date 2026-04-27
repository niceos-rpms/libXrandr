%bcond_with     32bit

%global tarball  libXrandr

Name:           libXrandr
Version:        1.5.4
Release:        1%{?dist}
Summary:        Library for managing screen and display settings
Summary(ru):    Библиотека для управления параметрами экрана и дисплея
License:        HPND-sell-variant
URL:            http://www.x.org
Source0:        https://xorg.freedesktop.org/archive/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       libX11 >= 1.6.0

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig(randrproto) >= 1.5.0
BuildRequires:  pkgconfig(x11) >= 1.6.0
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  xorg-x11-proto-devel
BuildRequires:  xorg-x11-util-macros

%description
libXrandr provides an Xlib-compatible API to the X Resize, Rotate and Reflect
(RandR) extension. It allows applications to query and change display
configuration at runtime, including resolution, refresh rate, and screen
orientation.

%description -l ru
libXrandr предоставляет Xlib-совместимый API к расширению X Resize, Rotate and
Reflect (RandR). Библиотека позволяет приложениям динамически изменять
конфигурацию дисплея, включая разрешение, частоту обновления и ориентацию экрана.

%package devel
Summary:        Development files for the libXrandr library
Summary(ru):    Разработка приложений с использованием библиотеки libXrandr
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries
required to build applications that use libXrandr.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и библиотеки разработки,
необходимые для сборки приложений, использующих libXrandr.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q -n %{tarball}-%{version}

%build
autoreconf -v --install --force

mkdir -pv build64
pushd build64
%configure64 --disable-static
make %{?_smp_mflags}
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static --enable-malloc0returnsnull
make %{?_smp_mflags}
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot} -name '*.la' -delete

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%doc AUTHORS COPYING
%{_libdir}/libXrandr.so.*

%files devel
%{_includedir}/X11/extensions/Xrandr.h
%{_libdir}/libXrandr.so
%{_libdir}/pkgconfig/xrandr.pc
%{_mandir}/man3/*.3*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
