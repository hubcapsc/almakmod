Name:           orangefs
Version:        1.0
Release:        1%{?dist}
Summary:        DKMS package for modified OrangeFS kernel module with folio support

License:        GPLv2
URL:            https://www.orangefs.org/
Source0:        orangefs.tar.gz

BuildArch:      noarch
Requires:       dkms
Requires:       kernel-devel
Requires:       make
Requires:       gcc

%description
This package provides the modified OrangeFS (PVFS2) kernel module with folio extensions for AlmaLinux/RHEL kernels, built via DKMS.

%prep
%setup -q -n orangefs

%install
mkdir -p %{buildroot}/usr/src/orangefs-1.0/
cp -r * %{buildroot}/usr/src/orangefs-1.0/

%post
dkms add -m orangefs -v 1.0 || true
dkms build -m orangefs -v 1.0 || true
dkms install -m orangefs -v 1.0 || true

%preun
dkms remove -m orangefs --all || true

%files
/usr/src/orangefs-1.0/

%changelog
* Tue Dec 08 2025 Mike Marshall <hubcap@omnibond.com> - 2.10.1-1
- Initial package with folio modifications for AlmaLinux.
