##
##  ripe-asused.spec -- OpenPKG RPM Specification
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
Name:         ripe-asused
Summary:      RIPE NCC Autonomous Systems Query
URL:          http://www.ripe.net/ripencc/pub-services/db/
Vendor:       RIPE NCC
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      RIPE NCC
Version:      3.72
Release:      20040218

#   list of sources
Source0:      ftp://ftp.ripe.net/tools/asused-%{version}.tar.gz
Source1:      asused.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 5.8.3-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    Asused is a tool for ISP IP administrators to check various aspects
    of IP allocations and assigments of Autonomous Systems (AS) as
    stored in the RIPE NCC database.

%track
    prog ripe-asused = {
        version   = %{version}
        url       = ftp://ftp.ripe.net/tools/
        regex     = asused-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n asused-%{version}

%build

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare

    #   install manual page
    %{l_prefix}/bin/perl-openpkg configure build install
    eval `%{l_prefix}/bin/perl -V:installarchlib -V:installprivlib -V:installvendorarch -V:installvendorlib`
    %{l_prefix}/bin/pod2man $RPM_BUILD_ROOT$installvendorlib/asused.pod >asused.1
    rm -f $RPM_BUILD_ROOT$installvendorlib/asused.pod
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 644 \
        asused.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   post-adjust installation files
    %{l_shtool} subst \
        -e "s;-Iblib/lib;;" \
        -e "s;'asused.conf';'%{l_prefix}/etc/ripe-asused/asused.conf';" \
        $RPM_BUILD_ROOT%{l_prefix}/bin/asused

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ripe-asused
    %{l_shtool} install -c -m 644 \
        %{SOURCE asused.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/ripe-asused/

    #   post-processing of installation tree
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} `cat perl-openpkg-files` \
        '%config %{l_prefix}/etc/ripe-asused/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

