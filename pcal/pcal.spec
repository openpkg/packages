##
##  pcal.spec -- OpenPKG RPM Specification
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
Name:         pcal
Summary:      Postscript Calendar
URL:          http://pcal.sourceforge.net/
Vendor:       Andrew Rogers et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Misc
License:      Open Source
Version:      4.7.1
Release:      20040207

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/pcal/pcal-%{version}.tar.gz
Patch0:       pcal.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    PCal produces nice looking Postscript Calendars for printing and
    filling out.

%track
    prog pcal = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/pcal/
        regex     = pcal-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        PCALINIT_CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LDFLAGS="%{l_ldflags}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/pcal
    %{l_shtool} install -c -s -m 755 \
        pcal $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        pcal.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/pcal.1
    %{l_shtool} install -c -m 644 \
        -e 's;/yourpath/pcal;%{l_prefix}/bin/pcal;' \
        -e 's;/yourpath/calendar;%{l_prefix}/share/pcal/calendar;' \
        pcal.cgi $RPM_BUILD_ROOT%{l_prefix}/share/pcal/
    %{l_shtool} install -c -m 644 \
        -e 's;http://yourpath/cgi-bin/pcal.cgi;pcal.cgi;' \
        pcal.html $RPM_BUILD_ROOT%{l_prefix}/share/pcal/
    %{l_shtool} install -c -m 644 \
        calendar $RPM_BUILD_ROOT%{l_prefix}/share/pcal/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

