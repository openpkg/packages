##
##  cracklib.spec -- OpenPKG RPM Specification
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
Name:         cracklib
Summary:      Filter guessable passwords
URL:          http://www.crypticide.com/users/alecm/
Vendor:       Alec Muffett
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Security
License:      Artistic
Version:      2.7
Release:      20040618

#   list of sources
Source0:      http://www.crypticide.com/users/alecm/security/cracklib,%{version}.tar.gz
Source1:      ftp://ftp.cerias.purdue.edu/pub/dict/wordlists/computer/common-passwords.txt.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    CrackLib is a library which may be used in a "passwd"-like program.
    The idea is simple: try to prevent users from choosing passwords
    that could be guessed by "Crack" by filtering them out, at source.

%track
    prog cracklib = {
        version   = %{version}
        url       = http://www.crypticide.com/users/alecm/security/
        regex     = cracklib,(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n cracklib,%{version}
    %{l_shtool} subst \
        -e 's;^\(DICTPATH\)=.*$;\1=$$DESTDIR%{l_prefix}/lib/pw_dict;' \
        -e 's;^\(SRCDICTS\)=.*$;\1=$$DESTDIR%{l_prefix}/share/cracklib/*;' \
        Makefile
    %{l_shtool} mkdir -f -p -m 755 share
    %{l_shtool} install -c -m 644 %{SOURCE1} share/
    %{l_prefix}/bin/gunzip share/*.gz

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    %{l_make} %{l_mflags -O} all

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix} \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/share/cracklib
    %{l_shtool} install -c -m 644 \
        cracklib/packer.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_shtool} install -c -m 644 \
        cracklib/libcrack.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        share/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/cracklib/
    %{l_shtool} install -c -m 755 \
        util/mkdict util/packer \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

