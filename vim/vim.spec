##
##  vim.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_vl  7.3
%define       V_vs  73
%define       V_pl  138

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        CORE
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20110305

#   package options
%option       with_x11        no
%option       with_features   normal
%option       with_multibyte  yes
%option       with_perl       no
%option       with_python     no
%option       with_tcl        no
%option       with_ruby       no
%option       with_shell      no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}.tar.bz2
Source2:      rc.vim
Source3:      vimrc
Patch0:       vim.patch
Patch1:       vim.patch.shell
Patch101:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.001
Patch102:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.002
Patch103:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.003
Patch104:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.004
Patch105:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.005
Patch106:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.006
Patch107:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.007
Patch108:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.008
Patch109:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.009
Patch110:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.010
Patch111:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.011
Patch112:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.012
Patch113:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.013
Patch114:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.014
Patch115:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.015
Patch116:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.016
Patch117:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.017
Patch118:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.018
Patch119:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.019
Patch120:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.020
Patch121:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.021
Patch122:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.022
Patch123:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.023
Patch124:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.024
Patch125:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.025
Patch126:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.026
Patch127:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.027
Patch128:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.028
Patch129:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.029
Patch130:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.030
Patch131:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.031
Patch132:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.032
Patch133:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.033
Patch134:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.034
Patch135:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.035
Patch136:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.036
Patch137:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.037
Patch138:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.038
Patch139:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.039
Patch140:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.040
Patch141:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.041
Patch142:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.042
Patch143:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.043
Patch144:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.044
Patch145:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.045
Patch146:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.046
Patch147:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.047
Patch148:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.048
Patch149:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.049
Patch150:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.050
Patch151:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.051
Patch152:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.052
Patch153:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.053
Patch154:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.054
Patch155:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.055
Patch156:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.056
Patch157:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.057
Patch158:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.058
Patch159:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.059
Patch160:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.060
Patch161:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.061
Patch162:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.062
Patch163:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.063
Patch164:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.064
Patch165:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.065
Patch166:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.066
Patch167:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.067
Patch168:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.068
Patch169:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.069
Patch170:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.070
Patch171:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.071
Patch172:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.072
Patch173:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.073
Patch174:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.074
Patch175:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.075
Patch176:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.076
Patch177:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.077
Patch178:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.078
Patch179:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.079
Patch180:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.080
Patch181:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.081
Patch182:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.082
Patch183:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.083
Patch184:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.084
Patch185:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.085
Patch186:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.086
Patch187:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.087
Patch188:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.088
Patch189:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.089
Patch190:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.090
Patch191:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.091
Patch192:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.092
Patch193:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.093
Patch194:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.094
Patch195:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.095
Patch196:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.096
Patch197:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.097
Patch198:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.098
Patch199:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.099
Patch200:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.100
Patch201:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.101
Patch202:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.102
Patch203:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.103
Patch204:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.104
Patch205:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.105
Patch206:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.106
Patch207:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.107
Patch208:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.108
Patch209:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.109
Patch210:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.110
Patch211:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.111
Patch212:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.112
Patch213:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.113
Patch214:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.114
Patch215:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.115
Patch216:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.116
Patch217:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.117
Patch218:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.118
Patch219:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.119
Patch220:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.120
Patch221:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.121
Patch222:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.122
Patch223:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.123
Patch224:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.124
Patch225:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.125
Patch226:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.126
Patch227:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.127
Patch228:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.128
Patch229:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.129
Patch230:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.130
Patch231:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.131
Patch232:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.132
Patch233:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.133
Patch234:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.134
Patch235:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.135
Patch236:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.136
Patch237:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.137
Patch238:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.138

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, ncurses
PreReq:       OpenPKG, openpkg >= 20100101, ncurses
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, gtk
PreReq:       X11, gtk
%endif
%if "%{with_perl}" == "yes"
BuildPreReq:  perl
PreReq:       perl
%endif
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
%if "%{with_tcl}" == "yes"
BuildPreReq:  tcl
PreReq:       tcl
%endif
%if "%{with_ruby}" == "yes"
BuildPreReq:  ruby
PreReq:       ruby
%endif
%if "%{with_shell}" == "yes"
BuildPreReq:  autoconf
%endif

%description
    Vim (Vi Improved) is a text editor that is upwards compatible
    with the classical Unix Vi. It can be used to edit any ASCII
    text. It is especially useful for editing programs. Vim offers
    a lot of enhancements not available in the traditional Vi. For
    example, Vim has multi level undo, multi windows and buffers, syntax
    highlighting, command line editing, filename completion, on-line
    help, and visual selection.

%track
    prog vim = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)\.tar\.(gz|bz2)
    }
    prog vim:patchlevel = {
        version   = %{V_vl}.%{V_pl}
        url       = ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/
        regex     = (%{V_vl}\.\d+)
    }

%prep
    #   unpack base distribution parts
    %setup -q -c
    %patch -p0
%if "%{with_shell}" == "yes"
    %patch -p0 -d vim73 -P 1
%endif

    #   apply bundle patchsets
    #   for patchset in 001-100; do
    #       %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.$patchset.gz |\
    #       %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    #   done

    #   apply remaining single patches
    i=1
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%03d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

    #   adjust introduction text for OpenPKG branding
    %{l_shtool} subst \
        -e 's;Modified by;Packaged by;' \
        vim%{V_vs}/src/version.c

    #   adjust paths to global configuration files
    %{l_shtool} subst \
        -e 's;^/\* \(#define SYS_VIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/vimrc";' \
        -e 's;^/\* \(#define SYS_GVIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/gvimrc";' \
        vim%{V_vs}/src/feature.h

%if "%{with_python}" == "yes"
    #   fix Python includes
    %{l_shtool} subst \
        -e 's;PYTHON_CFLAGS=.*$;PYTHON_CFLAGS="`python-config --includes`";' \
        vim%{V_vs}/src/auto/configure
%endif

%build
    #   configure package
    cd vim%{V_vs}/src
%if "%{with_shell}" == "yes"
    %{l_make} %{l_mflags} autoconf
%endif
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-local-dir=%{l_prefix} \
        --with-global-runtime=%{l_prefix}/lib/vim \
        --with-modified-by='%{l_openpkg_release}' \
        --with-tlib=ncurses \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --enable-gui=gtk \
        --with-gtk-prefix=%{l_prefix} \
        --disable-gtktest \
        --without-gnome \
%else
        --without-x \
        --disable-gui \
%endif
%if "%{with_features}" == "huge"
        --with-features=huge \
%else
%if "%{with_features}" == "big"
        --with-features=big \
%else
%if "%{with_features}" == "small"
        --with-features=small \
%else
        --with-features=normal \
%endif
%endif
%endif
%if "%{with_multibyte}" == "yes"
        --enable-multibyte \
%endif
%if "%{with_perl}" == "yes"
        --enable-perlinterp \
%endif
%if "%{with_python}" == "yes"
        --enable-pythoninterp \
        --with-python-config-dir=%{l_prefix}/lib/python/config \
%endif
%if "%{with_tcl}" == "yes"
        --enable-tclinterp \
%endif
%if "%{with_ruby}" == "yes"
        --enable-rubyinterp \
%endif
        --disable-nls
    %{l_shtool} subst \
        -e 's;^\(VIMRTDIR[^=]*=\).*;\1;' \
        Makefile

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   perform package installation procedure
    ( cd vim%{V_vs}/src
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man
    ) || exit $?

    #   strip down installation hierarchy
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/vim >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/xxd
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/xxd.1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/tools
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/macros

    #   add links for program runtime variants
    for link in vi ex rview rvim view vimdiff; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        ln $RPM_BUILD_ROOT%{l_prefix}/bin/vim \
           $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
        ln $RPM_BUILD_ROOT%{l_prefix}/man/man1/vim.1 \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
    done

    #   create installation area for addon packages
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/vim

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vim} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vim
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vimrc} $RPM_BUILD_ROOT%{l_prefix}/etc/vim/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/vim/vimrc'

%files -f files

%clean

%preun
    if [ $1 -eq 0 ]; then
        #   remove a (usually empty) "helptags" file of addon packages
        rm -f $RPM_INSTALL_PREFIX/lib/vim/doc/tags >/dev/null 2>&1 || true
    fi

