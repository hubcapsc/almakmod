
  In theory, a manually compiled kernel module built on alma 9 5.14.0-570.58
  could work on alma 9 5.14.whatever, and redhat 9 too. Kernel version
  and config are built into kernel modules, though, and such a module
  would have to be "force" loaded on all kernels other than
  5.14.0-570.58. A DKMS built kernel module, like the one I made on
  alma 5.14.0-570.58, should install and run on all alma 9 and
  redhat 9 machines.

  Besides the built in version and config "vermagic" problem, DKMS
  is supposed to also handle module signing for secure boot.

  So... if I included all the right dependencies and and other stuff
  in my DKMS config file, the DKMS orangefs kernel should always install
  and run on all Alma 9 and RedHat 9 machines because RedHat has a kernel
  ABI stability guarantee across all versions of RedHat 9.



  dnf install rpm-build dkms kernel-devel-$(uname -r)

  rpmdev-setuptree

  rpm -ivh kernel-5.14.0-570.58.1.el9_6.src.rpm.
    this unpacks the kernel spec file and sources to
    ~/rpmbuild/SPECS/kernel.spec and ~/rpmbuild/SOURCES/.

  Clone this repository, which was created from the orangefs
  source code in Alma 5.14.0-570.58 and then modified to
  support folios.

  git clone https://github.com/hubcapsc/almakmod orangefs

  tar up the orangefs directory into the rpmbuild/SOURCES
  directory. The -C thing results in an archive rooted
  in a relative pathname starting with "orangefs".
  
  tar -czf rpmbuild/SOURCES/orangefs.tar.gz -C orangefs .

  Add spec file: rpmbuild/SPECS/orangefs.spec

  rpmbuild -ba ~/rpmbuild/SPECS/orangefs.spec to create
  rpmbuild/RPMS/noarch/orangefs-1.0-1.el9.noarch.rpm

  dnf install ~/rpmbuild/RPMS/noarch/orangefs-1.0-1.el9.noarch.rpm

  load the kernel module: modprobe orangefs

  make the kernel module do something: 
  cat /sys/kernel/debug/orangefs/kernel-help



  here's how to manually build the module:

  make -C /lib/modules/5.14.0-570.58.1.el9_6.x86_64/build M=$PWD

  rpm -qf /lib/modules/5.14.0-570.58.1.el9_6.x86_64/build
    kernel-modules-core-5.14.0-570.58.1.el9_6.x86_64
