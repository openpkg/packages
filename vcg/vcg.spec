##
##  vcg.spec -- OpenPKG RPM Specification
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

%define       V_major  1.30
%define       V_vendor %{V_major}.r3.17
%define       V_opkg   %{V_major}.3.17

#   package information
Name:         vcg
Summary:      Visualization of Compiler Graphs
URL:          http://rw4.cs.uni-sb.de/users/sander/html/gsvcg1.html
Vendor:       Georg Sander
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Graphics
License:      GPL
Version:      %{V_opkg}
Release:      20030131

#   list of sources
Source0:      ftp://ftp.cs.uni-sb.de/pub/graphics/vcg/vcg.%{V_vendor}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, x11, make, gcc
PreReq:       OpenPKG, openpkg >= 20030103
AutoReq:      no
AutoReqProv:  no

%description
    vcg is the most badly packaged program in the OpenPKG world.

%prep
    %setup -q -n vcg.%{V_major}

%build
    x11lib=`%{l_prefix}/etc/rc --query x11_libdir`
    x11inc=`%{l_prefix}/etc/rc --query x11_incdir`

    # FIXME -- mlelstv
    # use vendor parser/lexer instead of running current
    # incompatible version of bison/flex
    cp tMakefile.tpl tMakefile
    %{l_shtool} subst \
        -e 's;BINPATHNAME;%{l_prefix}/bin;' \
        -e 's;MANPATHNAME;%{l_prefix}/man/man1;' \
        -e 's;MANEXTNAME;1;' \
        -e 's;VCGNAME;vcg;' \
        -e 's;CFLAGSNAME;-c %{l_cflags -O};' \
        -e 's;CLINKFLAGSNAME;-o;' \
        -e "s;ADDINCLUDEPATHNAME;-I%{l_prefix}/include -I${x11inc};" \
        -e "s;ADDLIBPATHNAME;-L%{l_prefix}/lib -L${x11lib};" \
        -e 's;ADDLIBSNAME;-lXext -lX11 -lm;' \
        -e 's;CCNAME;%{l_cc};' \
        -e 's;CCLINKNAME;%{l_cc};' \
        -e 's;FLEXNAME;false %{l_flex};' \
        -e 's;BISONNAME;false %{l_bison} -y -d;' \
        -e 's;MAKENAME;%{l_make} %{l_mflags};' \
        -e 's;SEDNAME;%{l_sed};' \
        -e 's;TOUCHNAME;touch;' \
        -e 's;parsegen;false parsegen-dummy;' \
        tMakefile

    cp preconf/globals.h src/globals.h

    %{l_make} -f tMakefile

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    for f in \
        demo/pbmrot90 demo/pbmshift demo/pbm2hp demo/vcgdemomaker \
        src/vcg ; do
        %{l_shtool} install -c -s -m 755 \
            $f $RPM_BUILD_ROOT%{l_prefix}/bin/
    done
    for f in \
        pbmrot90 pbmshift pbm2hp vcgdemomaker vcg ; do
        %{l_shtool} install -c -m 644 \
            man/$f.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/$f.1
    done
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

