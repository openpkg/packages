##
##  rfc.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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

#   package versions
%define       V_rfctool   3.2.3
%define       V_rfcindex  20071222
%define       V_services  20041012

#   package information
Name:         rfc
Summary:      Request For Comment (RFC) Retrival Tool
URL:          http://www.dewn.com/rfc/
Vendor:       Derrick Daugherty
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Searching
License:      PD
Version:      %{V_rfctool}
Release:      20071222

#   list of sources
Source0:      http://www.dewn.com/rfc/rfc-%{V_rfctool}.tar.gz
Source1:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/rfc/rfc-index-%{V_rfcindex}.txt
Source2:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/rfc/nmap-services-%{V_services}

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    This tool will allow you to specify a number of an RFC, or a string
    that you're looking for, and return all related RFC's. You can also
    throw in the -l switch and have it spawn a browser to view the RFC.
    This is 100 times faster than scouring the Web for the RFC.

%track
    prog rfc = {
        disabled
        comment   = "website no longer has any link to (still existing) tarball"
        version   = %{version}
        url       = http://www.dewn.com/rfc/
        regex     = rfc-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/var/rfc
    %{l_shtool} install -c -m 755 \
        -e "s;^#!.*;#!%{l_prefix}/bin/perl;" \
        -e "s;/usr/local/etc/rfc-index;%{l_prefix}/var/rfc/rfc-index.txt;" \
        -e "s;/usr/local/etc/nmap-services;%{l_prefix}/var/rfc/unix-services.txt;" \
        -e "s;/local/path/to/rfcs/;%{l_prefix}/var/rfc/;" \
        rfc-%{version} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/rfc
    %{l_shtool} install -c -m 644 \
        %{SOURCE nmap-services-%{V_services}} \
        $RPM_BUILD_ROOT%{l_prefix}/var/rfc/unix-services.txt
    %{l_shtool} install -c -m 644 \
        %{SOURCE rfc-index-%{V_rfcindex}.txt} \
        $RPM_BUILD_ROOT%{l_prefix}/var/rfc/rfc-index.txt
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

