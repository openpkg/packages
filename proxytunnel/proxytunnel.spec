##
##  proxytunnel.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         proxytunnel
Summary:      Secure Sheel Tunneling via HTTPS
URL:          http://proxytunnel.sourceforge.net/
Vendor:       Jos Visser, Mark Janssen et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      GPL
Version:      1.9.0
Release:      20080304

#   list of sources
Source0:      http://switch.dl.sourceforge.net/proxytunnel/proxytunnel-%{version}.tgz
Patch0:       proxytunnel.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, make, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  openssl
PreReq:       openssl
AutoReq:      no
AutoReqProv:  no

%description
    Proxytunnel is a program that connects stdin and stdout to an origin
    server somewhere in the Internet through an industry standard HTTPS
    proxy. This will allow you for example to access SSH servers when
    you normally only have HTTP/HTTPS access.

%track
    prog proxytunnel = {
        version   = %{version}
        url       = http://sourceforge.net/projects/proxytunnel/files/
        regex     = proxytunnel-(__VER__)\.tgz
    }

%prep
    %setup -q
    %patch -p0

%build
    export CC="%{l_cc} %{l_cflags -O}"
    export CPPFLAGS="%{l_cppflags openssl .}"
    export LDFLAGS="%{l_ldflags} -lssl -lcrypto"
    case "%{l_platform -t}" in
        *-sunos* ) LDFLAGS="$LDFLAGS -lnsl -lsocket" ;;
    esac
    %{l_make} %{l_mflags} \
        CC="$CC" \
        CPPFLAGS="$CPPFLAGS" \
        LDFLAGS="$LDFLAGS"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        proxytunnel $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        proxytunnel.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

