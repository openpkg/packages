##
##  csp.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         csp
Summary:      Certificate Service Provider
URL:          http://devel.it.su.se/projects/CSP/
Vendor:       Leif Johansson
Packager:     OpenPKG
Distribution: OpenPKG
Class:        PLUS
Group:        Cryptography
License:      GPL
Version:      0.26
Release:      20050714

#   list of sources
Source0:      ftp://ftp.it.su.se/pub/users/leifj/CSP-%{version}.tar.gz
Source1:      http://devel.it.su.se/projects/CSP/cspguide.pdf
Patch0:       csp.patch
Patch1:       csp.patch.cvs

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-term, perl-time, perl-sys
AutoReq:      no
AutoReqProv:  no

%description
    CSP is a Certificate Service Provider which allows running multiple
    Certificate Authorities (CA). OpenSSL is used for all operations.
    CSP can also generate a small CA website used to distribute
    certificates and CRLs.

%track
    prog csp = {
        version   = %{version}
        url       = ftp://ftp.it.su.se/pub/users/leifj/
        regex     = CSP-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n CSP-%{version}
    %patch -p0 -P 0 1

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/csp \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/csp \
        $RPM_BUILD_ROOT%{l_prefix}/share/csp \
        $RPM_BUILD_ROOT%{l_prefix}/var/csp/ca/csp
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        csp $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 \
        CSP.pm $RPM_BUILD_ROOT%{l_prefix}/libexec/csp/
    %{l_shtool} install -c -m 644 \
        %{SOURCE cspguide.pdf} $RPM_BUILD_ROOT%{l_prefix}/share/csp/
    ln -s ../../../etc/csp \
        $RPM_BUILD_ROOT%{l_prefix}/var/csp/ca/etc
    cp -rp ca/etc/* \
        $RPM_BUILD_ROOT%{l_prefix}/etc/csp/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/csp/*' \
        '%config %{l_prefix}/etc/csp/*/*' \
        '%config %{l_prefix}/etc/csp/*/*/*' \
        '%doc %{l_prefix}/share/csp/cspguide.pdf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

