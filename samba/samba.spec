##
##  samba.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESSED OR IMPLIED
##  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
##  MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
##  IN NO EVENT SHALL THE AUTHORS AND COPYRIGHT HOLDERS AND THEIR
##  CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
##  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
##  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF
##  USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
##  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
##  OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT
##  OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
##  SUCH DAMAGE.
##

#   package information
Name:         samba
Summary:      SMB/CIFS Server
URL:          http://www.samba.org/
Vendor:       Andrew Tridgell
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Filesystem
License:      GPL
Version:      2.2.8a
Release:      20040603

#   package options
%option       with_pam  no
%option       with_swat no

#   list of sources
Source0:      http://download.samba.org/samba/ftp/samba-%{version}.tar.gz
Source1:      smb.conf
Source2:      smb.hosts
Source3:      rc.samba
Patch0:       samba.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, perl
BuildPreReq:  openssl
PreReq:       openssl
%if "%{with_pam}" == "yes"
BuildPreReq:  PAM
PreReq:       PAM
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Samba is an open source software suite that provides seamless file
    and print services to SMB/CIFS clients.

%track
    prog samba = {
        disabled
        comment   = "rse: disabled because no longer trackable"
        version   = %{version}
        url       = http://download.samba.org/samba/ftp/
        regex     = samba-(2\.\d+\.\d+[a-z]?)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    cd source
    %{l_shtool} subst \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;g' \
        script/findsmb.in
    CC="%{l_cc}"
    CFLAGS="%{l_cflags -O}"
    CPPFLAGS="%{l_cppflags openssl} -DOPENSSL_DISABLE_OLD_DES_SUPPORT"
    LDFLAGS="%{l_ldflags}"
%if "%{with_pam}" == "yes"
    CPPFLAGS="$CPPFLAGS -I`%{l_prefix}/etc/rc --query pam_incdir`"
    LDFLAGS="$LDFLAGS -L`%{l_prefix}/etc/rc --query pam_libdir`"
%endif
    export CC
    export CFLAGS
    export LDFLAGS
    export CPPFLAGS
    ./configure \
        --prefix=%{l_prefix} \
        --localstatedir=%{l_prefix}/var/samba/run \
        --sysconfdir=%{l_prefix}/etc/samba \
        --with-privatedir=%{l_prefix}/var/samba/run \
        --with-sambaconfdir=%{l_prefix}/etc/samba \
        --with-lockdir=%{l_prefix}/var/samba/run \
        --with-swatdir=%{l_prefix}/share/samba \
        --with-codepagedir=%{l_prefix}/share/samba \
        --with-ssl \
        --with-sslinc=%{l_prefix}/include \
        --with-included-popt \
%if "%{with_pam}" == "yes"
        --with-pam \
%endif
        --with-vfs
    %{l_make} %{l_mflags -O} \
        CONFIGFILE=%{l_prefix}/etc/samba/smb.conf \
        LMHOSTSFILE=%{l_prefix}/etc/samba/smb.hosts

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/samba \
        $RPM_BUILD_ROOT%{l_prefix}/var/samba \
        $RPM_BUILD_ROOT%{l_prefix}/share/samba \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/samba \
        $RPM_BUILD_ROOT%{l_prefix}/var/samba/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/samba/spool \
        $RPM_BUILD_ROOT%{l_prefix}/var/samba/netlogon \
        $RPM_BUILD_ROOT%{l_prefix}/var/samba/profiles
    ( cd source
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          BASEDIR=$RPM_BUILD_ROOT%{l_prefix} \
          CONFIGDIR=$RPM_BUILD_ROOT%{l_prefix}/etc/samba \
          VARDIR=$RPM_BUILD_ROOT%{l_prefix}/var/samba/run \
          SWATDIR=$RPM_BUILD_ROOT%{l_prefix}/share/samba \
          CODEPAGEDIR=$RPM_BUILD_ROOT%{l_prefix}/share/samba \
          CONFIGFILE=%{l_prefix}/etc/samba/smb.conf \
          LMHOSTSFILE=%{l_prefix}/etc/samba/smb.hosts
    ) || exit $?
    l_hostname=`%{l_shtool} echo -e %h%d`
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        -e "s;@l_hostname@;$l_hostname;g" \
        %{SOURCE smb.conf} \
        %{SOURCE smb.hosts} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/samba/
    for file in make_printerdef make_smbcodepage make_unicodemap \
        testparm testprns; do
        mv $RPM_BUILD_ROOT%{l_prefix}/bin/$file \
           $RPM_BUILD_ROOT%{l_prefix}/libexec/samba/$file
    done
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/samba/using_samba
%if "%{with_swat}" != "yes"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/samba/help
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/samba/images
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/samba/include
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/sbin/swat
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/libexec/samba/* >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.samba} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/samba/*' \
        '%attr(1777,%{l_musr},%{l_mgrp}) %{l_prefix}/var/samba/spool' \
        '%attr(1777,%{l_musr},%{l_mgrp}) %{l_prefix}/var/samba/profiles'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%pre
    #   before upgrade, save status and stop service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} samba status 2>/dev/null | tee %{l_tmpfile}`
    %{l_rc} samba stop 2>/dev/null
    exit 0

%post
%if "%{with_pam}" == "yes"
    if [ $1 -eq 1 ]; then
        #   after install, add PAM configuration entry
        $RPM_INSTALL_PREFIX/sbin/pamtool --add --smart --name=smbd
    fi
%endif
    if [ $1 -eq 2 ]; then
        #   after upgrade, restore status
        { eval `cat %{l_tmpfile}`; rm -f %{l_tmpfile}; true; } >/dev/null 2>&1
        [ ".$samba_active" = .yes ] && %{l_rc} samba start
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} samba stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/samba/run/log.[sn]mbd* >/dev/null 2>&1 || true
%if "%{with_pam}" == "yes"
    #   remove PAM configuration entry
    $RPM_INSTALL_PREFIX/sbin/pamtool --remove --smart --name=smbd
%endif
    exit 0

