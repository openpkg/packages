##
##  aide.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         aide
Summary:      Advanced Intrusion Detection Environment
URL:          http://aide.sourceforge.net/
Vendor:       R. Lehti & P. Virolainen
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Security
License:      GPL
Version:      0.10
Release:      20040920

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/aide/aide-%{version}.tar.gz
Source1:      aide.conf
Source2:      rc.aide
Source3:      fsl.aide
Patch0:       aide.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, bison, flex, gcc
BuildPreReq:  mhash, zlib
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       mhash, zlib
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Aide is an intrusion detection system for checking the integrity of
    files.

%track
    prog aide = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/aide/
        regex     = aide-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    case "%{l_platform -t}" in
        *-freebsd* )
            %{l_shtool} subst -e 's;^\(#define AIDE_BLKCNT_TYPE\) blkcnt_t.*$;\1 int64_t;' config.h.in
            echo "#define HAVE_STRNSTR 1" >>config.h.in
            ;;
        *-sunos* )
            %{l_shtool} subst -e 's;LD_STATIC_FLAG=.-static.;LD_STATIC_FLAG="";' configure
            ;;
    esac

%build
    #   marvelling about its beauty
    %{l_shtool} subst \
        -e 's;//\(.*\);/*\1*/;g' \
        src/*.c

    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/aide \
        --with-dbhmactype=sha1 \
        --with-dbhmackey=T3BlblBLRyBNYWludGFpbmVy \
        --with-zlib=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/aide \
        $RPM_BUILD_ROOT%{l_prefix}/var/aide
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   supply empty default configuration (just in order to tag it as config)
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE aide.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/aide/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.aide} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.aide} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   strip installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/locale >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/*       >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/aide/*' \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.aide'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

