##
##  microemacs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base_release   20090909
%define       V_base_version   20091011
%define       V_macros_release 20090909
%define       V_macros_version 20091017
%define       V_subdir         091011

#   package information
Name:         microemacs
Summary:      MicroEMACS, JASSPA Distribution
URL:          http://www.jasspa.org/
Vendor:       Dave Conroy, Daniel M. Lawrence et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Editor
License:      GPL
Version:      %{V_base_version}
Release:      20100110

#   list of sources
Source0:      http://www.jasspa.com/release_%{V_base_release}/jasspa-mesrc-%{V_base_version}.tar.gz
Source1:      http://www.jasspa.com/release_%{V_macros_release}/jasspa-metree-%{V_macros_version}.tar.gz
Source2:      http://www.jasspa.com/release_%{V_base_release}/me.1
Patch0:       microemacs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    This is MicroEMACS, JASSPA distribution. It is a popular, portable
    and largely improved version of MicroEMACS, one of the most popular
    tiny clones of the famous GNU EMACS text-editor.

%track
    prog microemacs = {
        version   = %{V_base_version}
        url       = http://www.jasspa.com/downsrc.html
        regex     = jasspa-mesrc-(__VER__)\.tar\.gz
    }
    prog microemacs:macros = {
        version   = %{V_macros_version}
        url       = http://www.jasspa.com/downsrc.html
        regex     = jasspa-metree-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0
    rm -f jasspa/macros/me.ehf

%build
    ( cd me%{V_subdir}/src
      %{l_shtool} subst \
          -e 's;\(_DEFAULT_SEARCH_PATH[^"]*"\).*\("\);\1%{l_prefix}/share/microemacs\2;' \
          emain.h
      ./build -t c
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/microemacs/macros
    %{l_shtool} install -c -s -m 755 \
        me%{V_subdir}/src/mec $RPM_BUILD_ROOT%{l_prefix}/bin/me
    %{l_shtool} install -c -m 644 \
        %{SOURCE me.1} $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        jasspa/macros/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/microemacs/macros/
    ln  $RPM_BUILD_ROOT%{l_prefix}/bin/me \
        $RPM_BUILD_ROOT%{l_prefix}/bin/microemacs
    ln  $RPM_BUILD_ROOT%{l_prefix}/man/man1/me.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/microemacs.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

