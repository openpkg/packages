##
##  rakudo.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg  2014.10
%define       V_dist  2014.10

#   package information
Name:         rakudo
Summary:      Rakudo Perl 6
URL:          http://rakudo.org/
Vendor:       Rakudo Development Team
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      Artistic
Version:      %{V_opkg}
Release:      20141030

#   list of sources
Source0:      https://github.com/rakudo/rakudo/archive/%{V_dist}.tar.gz
Patch0:       rakudo.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, perl, bison
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  parrot >= 5.10.0, nqp >= 2013.12, gmp, libffi
PreReq:       parrot >= 5.10.0, nqp >= 2013.12, gmp, libffi
AutoReq:      no
AutoReqProv:  no

%description
    Rakudo is the Perl 6 implementation based on the Parrot virtual
    machine.

%track
    prog rakudo = {
        version   = %{V_dist}
        url       = https://github.com/rakudo/rakudo/releases
        regex     = rakudo-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n rakudo-%{V_dist}
    %patch -p0

%build
    %{l_prefix}/bin/perl Configure.pl \
        --backends=parrot \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

