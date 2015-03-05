Summary: NSS module to look up users in /usr/lib/passwd too
Name: nss-altfiles
Version: 0
Release: 2.atomic.git20131217gite2a80593%{?dist}
#VCS: https://github.com/aperezdc/nss-altfiles
Source0: nss-altfiles.tar.xz
License: LGPLv2+
URL: https://github.com/aperezdc/nss-altfiles
Patch0: build-sys-Honor-libdir.patch

BuildRequires: glibc-devel

%description
When installed, this package allows looking up users
in /usr/lib/passwd, similarly, groups in /usr/lib/group.

%prep
%setup -q -n nss-altfiles
%patch0 -p1

%build
env CFLAGS=%{_optflags} ./configure --prefix=%{_prefix} --libdir=%{_libdir}
make %{?_smp_mflags}

%install
make install DESTDIR=$RPM_BUILD_ROOT

%files
%doc README.md
%{_libdir}/*.so.*

%changelog
* Fri Dec 19 2014 Colin Walters <walters@redhat.com> - 0-2.atomic.git20131217gite2a80593
- Rebuild for 7.1

* Thu Jun 12 2014 Colin Walters <walters@redhat.com>
- Initial packaging
