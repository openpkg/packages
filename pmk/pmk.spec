##
##  pmk.spec -- OpenPKG RPM Specification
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
Name:         pmk
Summary:      Pre Make Kit
URL:          http://pmk.sourceforge.net/
Vendor:       Damien Couderc et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      BSD
Version:      0.7.13
Release:      20040213

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/pmk/pmk-snap-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    PMK (Pre Make Kit) is a dependency configuring tool. It aims to
    be considered as an alternative to GNU autoconf, GNU libtool and
    pkg-config. The goals are to use a data file instead of a shell
    script, to try to keep the needed dependencies near from zero, to
    make it easy to use for users and developers, to provide the package
    in a free and usable license for everybody (BSD) and to limit the
    changes in sources for a transition from GNU autoconf.

%track
    prog pmk = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/pmk/
        regex     = pmk-snap-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n pmk-current

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    PREFIX="%{l_prefix}" \
    SYSCONFDIR="%{l_prefix}/etc" \
    ./pmkcfg.sh
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/pmk
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/pmk/pmk.conf.sample \
        $RPM_BUILD_ROOT%{l_prefix}/etc/pmk/pmk.conf
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/pmk/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

