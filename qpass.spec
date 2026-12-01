Name:		qpass
Summary:	Qt password manager
Version:	1.3.2
Release:	1
License:	GPLv2+
Group:		Databases
URL:		https://qpass.sourceforge.net/
Source0:	http://downloads.sourceforge.net/project/qpass/source/%{name}-%{version}.tar.bz2
Patch0:		qpass-1.3.2-qt5.patch
BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	qt5-linguist-tools
BuildRequires:	qmake5
BuildRequires:	pkgconfig(Qt5Core)
BuildRequires:	pkgconfig(Qt5Widgets)
BuildRequires:	pkgconfig(Qt5Network)
BuildRequires:	pkgconfig(libgcrypt)
BuildRequires:	pkgconfig(gpg-error)
BuildSystem:	cmake

%description
QPass is an open source password manager with a built-in password
generator. Logins and passwords are stored in a database encrypted with
AES-256. Each entry can also keep a name, a URL, and a description.

%prep
%setup -q
%patch 0 -p1

%install -a
rm -f %{buildroot}%{_datadir}/%{name}/COPYING
rm -f %{buildroot}%{_datadir}/%{name}/README

%files
%license COPYING
%doc ChangeLog README
%{_bindir}/qpass
%{_datadir}/applications/%{name}.desktop
%{_datadir}/%{name}
%{_iconsdir}/hicolor/*/apps/qpass.png
%{_datadir}/pixmaps/qpass.png
