##
##  mathomatic.spec -- OpenPKG RPM Specification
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
Name:         mathomatic
Summary:      Computer Algebra System
URL:          http://www.mathomatic.com/
Vendor:       George Gesslein
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Algorithm
License:      Open Source
Version:      11.6e
Release:      20050123

#   list of sources
Source0:      http://www.panix.com/~gesslein/mathomatic-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  readline, ncurses
PreReq:       readline, ncurses
AutoReq:      no
AutoReqProv:  no

%description
    Mathomatic is is a highly portable, general purpose Computer Algebra
    System (CAS).

%track
    prog mathomatic = {
        version   = %{version}
        url       = http://mathomatic.orgserve.de/math/
        regex     = changes\.txt">"(__VER__)"</a>
    }

%prep
    %setup -q

%build
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        CFLAGS='%{l_cflags -O} %{l_cppflags} -DUNIX -DREADLINE -DVERSION=\"%{version}\"' \
        LDFLAGS="%{l_ldflags}" \
        LIBS="-lreadline -lcurses -lm"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/mathomatic
    %{l_shtool} install -c -s -m 755 \
        mathomatic $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/mathomatic.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        doc/manual.htm \
        $RPM_BUILD_ROOT%{l_prefix}/share/mathomatic/manual.html
    %{l_shtool} install -c -m 644 \
        doc/am.htm $RPM_BUILD_ROOT%{l_prefix}/share/mathomatic/am.html
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

