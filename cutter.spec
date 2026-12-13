Summary:	Aborts TCP/IP connections
Summary(pl.UTF-8):	Przerywanie połączeń TCP/IP
Name:		cutter
Version:	1.04
Release:	1
License:	GPL v2
Group:		Applications/Networking
# 404
#Source0:	http://www.lowth.com/cutter/software/%{name}-%{version}.tgz
Source0:	https://distfiles.alpinelinux.org/distfiles/v3.25/%{name}-%{version}.tgz
# Source0-md5:	0efbf3c62ab0bdba39b083ad023914de
Patch0:		%{name}-includes.patch
Patch1:		%{name}-format.patch
# defunct now
#URL:		http://www.lowth.com/cutter
#URL:		http://www.digitage.co.uk/cutter
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Cutter is an open source program that allows Linux firewall
administrators to abort TCP/IP connections routed over the firewall or
router on which it is run.

%description -l pl.UTF-8
Cutter jest programem z otwartymi źródłami, który umożliwia
administratorom linuksowych zapór sieciowych na przerywanie
połączeń TCP/IP, które przetrasowały się przez firewall lub
router, na którym został on uruchomiony.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1

%build
%{__cc} %{rpmldflags} %{rpmcflags} %{rpmcppflags} -o cutter cutter.c

%install
rm -rf $RPM_BUILD_ROOT
install -D %{name} $RPM_BUILD_ROOT%{_sbindir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README
%attr(755,root,root) %{_sbindir}/cutter
