##
##  vfu.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
Name:         vfu
Summary:      Visual File Utility
URL:          https://cade.noxrun.com/projects/vfu/
Vendor:       Vladi Belperchinov-Shabanski
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      GPL
Version:      5.00
Release:      20230131

#   list of sources
Source0:      https://cade.noxrun.com/projects/vfu/vfu-%{version}.tar.gz
Patch0:       vfu.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  ncurses, pcre
PreReq:       ncurses, pcre

%description
    VFU is console (text mode) file manager. It covers all file managing
    needs and offer large set of behaviour options.

%track
    prog vfu = {
        version   = %{version}
        url       = http://cade.datamax.bg/vfu/#download
        regex     = vfu-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    ( cd vslib
      %{l_make} %{l_mflags} \
          CC="%{l_cxx}" CC_1="%{l_cxx}" CC_2="%{l_cxx}" CC_3="%{l_cxx}" \
          LD="%{l_cxx}" LD_1="%{l_cxx}" LD_2="%{l_cxx}" LD_3="%{l_cxx}" \
          CCDEF="%{l_cflags -O} %{l_cppflags ncurses .} -DFILENAME_CONF_GLOBAL0=\\\"%{l_prefix}/etc/vfu/vfu.conf\\\"" \
          LDDEF="%{l_ldflags}"
    ) || exit $?
    ( cd vstring
      %{l_make} %{l_mflags} \
          CC="%{l_cxx}" CC_1="%{l_cxx}" CC_2="%{l_cxx}" CC_3="%{l_cxx}" \
          LD="%{l_cxx}" LD_1="%{l_cxx}" LD_2="%{l_cxx}" LD_3="%{l_cxx}" \
          CCDEF="%{l_cflags -O} %{l_cppflags ncurses .} -DFILENAME_CONF_GLOBAL0=\\\"%{l_prefix}/etc/vfu/vfu.conf\\\"" \
          LDDEF="%{l_ldflags}"
    ) || exit $?
    ( cd vfu
      %{l_make} %{l_mflags} \
          CC="%{l_cxx}" CC_1="%{l_cxx}" CC_2="%{l_cxx}" \
          LD="%{l_cxx}" LD_1="%{l_cxx}" LD_2="%{l_cxx}" \
          CCDEF="%{l_cflags -O} %{l_cppflags ncurses .} -DFILENAME_CONF_GLOBAL0=\\\"%{l_prefix}/etc/vfu/vfu.conf\\\"" \
          LDDEF="%{l_ldflags}"
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vfu \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        vfu/vfu $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        vfu.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        vfu.conf $RPM_BUILD_ROOT%{l_prefix}/etc/vfu/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/vfu/*'

%files -f files

%clean

