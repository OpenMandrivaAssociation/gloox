#define _requires_exceptions libresolv.so.2(GLIBC_PRIVATE)

%define lib_major       18
%define lib_name        %mklibname %{name}
%define lib_name_d      %mklibname %{name} -d
%define lib_name_d_s    %mklibname %{name} -d -s

%bcond_with  gnutls
# The LTO configure rewrite drops "sed -n" from libtool's symbol pipe,
# and libgloox.la is never written. This also leaves -flto off.
%define _disable_lto 1

Name:           gloox
Version:	1.0.28
Release:	2
Summary:        C++ Jabber/XMPP library
URL:            https://camaya.net/gloox/
Source0:	http://camaya.net/download/%{name}-%{version}.tar.bz2
Patch0:		gloox-compile.patch
Patch1:		gloox-1.0.28-openssl4.patch
License:        GPLv2+
Group:          Networking/Remote access
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:  libidn-devel
BuildRequires:  pkgconfig(iksemel)
%if %with gnutls
BuildRequires:  pkgconfig(gnutls)
%else
BuildRequires:  pkgconfig(openssl)
%endif

%description
gloox is a C++ Jabber/XMPP library which takes care of the
low-level protocol stuff. Additionally, it offers high-level
interfaces for interaction with an XMPP server. It is released
under the GNU GPL. Commercial licenses are available.

%package -n %{lib_name}
Summary:        Libraries for %{name}
Group:          Networking/Instant messaging
Obsoletes:      %{name} < %{version}-%{release}
Provides:       %{name} = %{version}-%{release}

%description -n %{lib_name}
%{name} librairies.

%package -n %{lib_name_d}
Summary:        Headers for %{name}
Group:          Networking/Instant messaging
Provides:       lib%{name}-devel = %{version}-%{release}
Provides:       %{name}-devel = %{version}-%{release}
Requires:       %{lib_name} = %{version}-%{release}
Obsoletes:      %mklibname -d gloox 7
Obsoletes:	%mklibname -d gloox 4
Obsoletes:	%mklibname -d gloox 0

%description -n %{lib_name_d}
Headers for %{name} librairies.

%package -n %{lib_name_d_s}
Summary:        Static libraries for %{name}
Group:          Networking/Instant messaging
Provides:       lib%{name}-static-devel = %{version}-%{release}
Provides:       %{name}-static-devel = %{version}-%{release}
Requires:       %{lib_name_d} = %{version}-%{release}
Obsoletes:      %mklibname -d -s gloox 7
Obsoletes:      %mklibname -d -s gloox 4
Obsoletes:      %mklibname -d -s gloox 0

%description -n %{lib_name_d_s}
Headers for %{name} librairies.

%prep
%autosetup -p1
# slibtool passes this flag through to the compiler, which rejects it.
sed -i 's/-no-allow-shlib-undefined//' src/Makefile.am src/Makefile.in

%build
%{configure} \
%if %with gnutls
        --with-gnutls      \
%else
        --without-gnutls       \
%endif
        --enable-static \
        --with-examples=no \
        --with-tests=no

# The generated libtool script embeds slibtool's stub ltmain.sh and exits 0
# without linking. Drive the real implementation explicitly.
%make_build LIBTOOL=slibtool

%install
%make_install LIBTOOL=slibtool

%files -n %{lib_name}
%doc AUTHORS COPYING 
%{_libdir}/lib*%{name}.so.%{lib_major}*

%files -n %{lib_name_d}
%{_bindir}/gloox-config
%{_includedir}/gloox/
%{_libdir}/lib*%{name}.so
%{_libdir}/pkgconfig/gloox.pc

%files -n %{lib_name_d_s}
%{_libdir}/lib*%{name}*.a
