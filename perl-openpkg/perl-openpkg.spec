##
##  perl-openpkg.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_perl   5.8.3

#   package information
Name:         perl-openpkg
Summary:      OpenPKG Perl Module Build Utility
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      PD
Version:      %{V_perl}
Release:      20040318

#   list of sources
Source0:      perl-openpkg.pl

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040217, perl >= %{V_perl}
PreReq:       OpenPKG, openpkg >= 20040217, perl >= %{V_perl}
PreReq:       gcc
AutoReq:      no
AutoReqProv:  no

%description
    perl-openpkg is a small OpenPKG-specific packaging utility which
    simplifies the build procedures in the various OpenPKG packages
    which include Perl modules. It is intended for internal use by those
    OpenPKG packages only.

%track
    prog perl-openpkg = {
        disabled
        comment   = "rse: no vendor tarball possible, because we are the vendor ;-)"
        version   = 0
        url       = http://cvs.openpkg.org/openpkg-src/
        regex     = perl-openpkg.sh
    }

%prep
    %setup -T -c
    cp %{SOURCE perl-openpkg.pl} .

%build
    %{l_prefix}/bin/pod2man \
        --quotes=none \
        --section=1 --center='OpenPKG Perl Module Build Utility' \
        --release="%{release}" --date='%{l_openpkg_release}' \
        perl-openpkg.pl >perl-openpkg.1

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        perl-openpkg.pl \
        $RPM_BUILD_ROOT%{l_prefix}/bin/perl-openpkg
    %{l_shtool} install -c -m 644 \
        perl-openpkg.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

