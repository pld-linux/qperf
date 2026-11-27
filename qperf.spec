Summary:	Measure socket and RDMA performance
Summary(pl.UTF-8):	Pomiar wydajności gniazd i RDMA
Name:		qperf
Version:	0.4.11
Release:	1
License:	BSD or GPL v2
Group:		Networking/Utilities
Source0:	https://github.com/linux-rdma/qperf/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	8ef6f0c0124a4eee447f39479c62a992
URL:		https://github.com/linux-rdma/qperf
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libibverbs-devel
BuildRequires:	librdmacm-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Measure socket and RDMA performance.

%description -l pl.UTF-8
Pomiar wydajności gniazd i RDMA.

%prep
%setup -q

%build
touch NEWS ChangeLog
%{__aclocal}
%{__automake} --foreign --add-missing --copy
%{__autoconf}
%configure

%{__make}

#CFLAGS="%{rpmcflags}" \
#LDFLAGS="%{rpmldflags}" \
#%{__make} \
#	CC="%{__cc}" \
#	prefix=%{_prefix} \
#	libpath=%{_libdir} \
#	binpath=%{_bindir}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS README
%attr(755,root,root) %{_bindir}/qperf
%{_mandir}/man1/qperf.1*
