##
##  soapbox.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         soapbox
Summary:      Filesystem Path Restrictions
URL:          http://dag.wieers.com/home-made/soapbox/
Vendor:       Dag Wieers
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      GPL
Version:      0.3.1
Release:      20120406

#   list of sources
Source0:      http://dag.wieers.com/home-made/soapbox/soapbox-%{version}.tar.bz2
Source1:      soapbox.c
Patch0:       soapbox.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, config
PreReq:       OpenPKG, openpkg >= 20100101

%description
    Soapbox allows to restrict processes to write only to those places
    you want. Read-access however is still based on file-permissions.
    By preloading the Soapbox library, you can run programs as root
    and monitor which writes/changes are made, without them really
    happening.

%track
    prog soapbox = {
        version   = %{version}
        url       = http://dag.wieers.com/home-made/soapbox/
        regex     = soapbox-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0
    cp %{SOURCE soapbox.c} libsoapbox.c

%build
    LIBS="-lm"
    case "%{l_platform -t}" in
        *-linux* ) LIBS="-ldl -lm" ;;
    esac
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LIBS="$LIBS"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/soapbox \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -m 755 \
        soapbox.so $RPM_BUILD_ROOT%{l_prefix}/libexec/soapbox/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        soapbox.sh $RPM_BUILD_ROOT%{l_prefix}/sbin/soapbox
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

