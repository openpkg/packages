##
##  poweradmin.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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

#   FIXME: mlelstv: JUNK because no apache config

#   package information
Name:         poweradmin
Summary:      Web-based front-end for the PowerDNS
URL:          http://www.poweradmin.org/
Vendor:       The PowerAdmin Team
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Network
License:      QPL
Version:      1.2.4
Release:      20030305

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/poweradmin/poweradmin-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103
PreReq:       OpenPKG, openpkg >= 20030103, apache, apache::with_php = yes
AutoReq:      no
AutoReqProv:  no

%description
    This project is a web-based front-end for the PowerDNS
    (www.powerdns.com) DNS server. The goal is to create a web-based
    administration system that is more comprehensive in features and
    support than any other administration system currently existing. We
    aim to surpass the simplicity of webmin and keep the usability of
    phpMyAdmin.

%prep
    %setup -q

%build

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/inc \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/images \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/style \
        $RPM_BUILD_ROOT%{l_prefix}/share/poweradmin
    %{l_shtool} install -c -m 644 \
        inc/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/inc
    %{l_shtool} install -c -m 644 \
        images/* \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/images
    %{l_shtool} install -c -m 644 \
        style/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin/style
    %{l_shtool} install -c -m 644 \
        docs/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/poweradmin

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

