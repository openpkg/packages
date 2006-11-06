##
##  sh.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         sh
Summary:      Traditional Bourne-Shell
URL:          http://heirloom.sourceforge.net/sh.html
Vendor:       Caldera, Sun, Gunnar Ritter
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Shell
License:      BSD/CDDL
Version:      050706
Release:      20061106

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/heirloom/heirloom-sh-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    The Heirloom Bourne Shell is a portable variant of the traditional
    Unix Bourne shell. It has been derived from OpenSolaris code and
    thus implements the SVR4/SVID3 level of the shell. Although the
    Bourne shell is not POSIX-conforming because the POSIX.2 standard
    introduced requirements for the shell that were incompatible with
    existing Bourne shell behavior, it remains the father of all Unix
    shell scripting languages. Most scripts that run in the Heirloom
    Bourne Shell will run with any Unix shell that is still in use in
    the twenty-first century.

%track
    prog sh = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/heirloom/
        regex     = heirloom-sh-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n heirloom-sh-%{version}

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        PREFIX=%{l_prefix} \
        SV3BIN=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        ROOT=$RPM_BUILD_ROOT \
        PREFIX=%{l_prefix} \
        SV3BIN=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man \
        UCBINST="%{l_shtool} install -c" \
        LNS="ln"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

