##
##  djbdns.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_djbdns 1.05
%define       V_manual 20021211

#   package information
Name:         djbdns
Summary:      Collection of Domain Name System tools
URL:          http://cr.yp.to/djbdns.html
Vendor:       D. J. Berstein
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Misc
License:      GPL
Version:      %{V_djbdns}
Release:      20030707

#   list of sources
Source0:      http://cr.yp.to/djbdns/djbdns-%{V_djbdns}.tar.gz
Source1:      http://smarden.org/pape/djb/manpages/djbdns-%{V_djbdns}-man-%{V_manual}.tar.gz
Source2:      rc.djbdns
Source3:      djbdnssetup
Source4:      djbdnsrunsvc
Source5:      dnsroots.global
Patch0:       djbdns.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103
PreReq:       OpenPKG, openpkg >= 20030103
AutoReq:      no
AutoReqProv:  no

%description
    djbdns is a collection of Domain Name System tools.

%prep
    %setup0 -q
    %setup1 -q -a 1
    %patch -p0

%build
    echo %{l_cc} %{l_cppflags} >conf-cc
    echo %{l_cc} %{l_ldflags} >conf-ld
    echo %{l_prefix} >conf-home
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/djbdns \
        $RPM_BUILD_ROOT%{l_prefix}/var/djbdns \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/djbdns/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man5 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8
    for f in \
        axfr-get cachetest dnsfilter dnsip dnsipq dnsmx dnsname \
        dnsq dnsqr dnstrace dnstxt pickdns-data random-ip \
        rbldns-data tinydns-data tinydns-edit tinydns-get ; do
        %{l_shtool} install -c -s -m 755 \
            $f \
            $RPM_BUILD_ROOT%{l_prefix}/bin/
    done
    for f in \
        dnstracesort ; do
            %{l_shtool} install -c -m 755 \
                $f \
                $RPM_BUILD_ROOT%{l_prefix}/bin/
    done
    for f in \
        axfrdns-conf dnscache-conf pickdns-conf rbldns-conf \
        tinydns-conf walldns-conf ; do
        %{l_shtool} install -c -s -m 755 \
            $f \
            $RPM_BUILD_ROOT%{l_prefix}/sbin/
    done
    for f in \
        axfrdns dnscache pickdns rbldns tinydns walldns ; do
        %{l_shtool} install -c -s -m 755 \
            $f \
            $RPM_BUILD_ROOT%{l_prefix}/libexec/djbdns/bin/
    done
    %{l_shtool} install -c -m 644 \
        %{SOURCE dnsroots.global} $RPM_BUILD_ROOT%{l_prefix}/etc/djbdns/
    for i in 1 5 8; do
        for f in djbdns-man/*.$i; do
            %{l_shtool} install -c -m 644 \
                $f $RPM_BUILD_ROOT%{l_prefix}/man/man$i/
        done
    done
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE rc.djbdns} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE djbdnssetup} \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_ruid@;%{l_ruid};g' \
        -e 's;@l_rgid@;%{l_rgid};g' \
        %{SOURCE djbdnsrunsvc} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/djbdns/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(0700,%{l_susr},%{l_sgrp}) %{l_prefix}/sbin/djbdnssetup'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%preun
    if [ $1 -eq 0 ]; then
        $RPM_INSTALL_PREFIX/etc/rc djbdns stop
    fi

