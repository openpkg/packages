##
##  milter-regex.spec -- OpenPKG RPM Package Specification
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
Name:         milter-regex
Summary:      Reject mail matching regular expressions
URL:          http://www.benzedrine.cx/milter-regex.html
Vendor:       daniel@benzedrine.cx
Packager:     OpenPKG
Distribution: OpenPKG
Class:        JUNK
Group:        Mail
License:      BSD
Version:      1.5
Release:      20060917

#   package options
%option       with_fsl         yes

#   list of sources
Source0:      http://www.benzedrine.cx/milter-regex-%{version}.tar.gz
Source1:      rc.milter-regex
Source2:      fsl.milter-regex

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, bison, sendmail >= 8.13.0
PreReq:       OpenPKG, openpkg >= 20040130, sendmail
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    milter-regex is a very simple plugin that rejects or discards messages
    matching regular expressions. It doesn't add much processing overhead,
    so even a busy mail server can afford to run it.

%track
    prog milter-regex = {
        version   = %{version}
        url       = http://www.benzedrine.cx/
        regex     = milter-regex-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;/etc/milter-regex.conf;%{l_prefix}/etc/milter-regex/milter-regex.conf;g' \
        milter-regex.c milter-regex.8

%build
    byacc -d parse.y
    cf=""
    lf=""
    case "%{l_platform -t}" in
          *-freebsd*) cf="-pthread"; lf="" ;;
          *-linux*)   cf="-pthread"; lf="" ;;
          *-hpux*)    cf="-pthread"; lf="" ;;
          *-sunos*)   cf=""; lf="-lpthread -lsocket -lnsl -lresolv" ;;
          *-aix*)     cf="-pthread"; lf="" ;;
    esac
    %{l_cc} \
        -o milter-regex \
        %{l_cflags -O} $cf %{l_cppflags} \
        eval.c strlcpy.c y.tab.c milter-regex.c \
        %{l_fsl_ldflags} %{l_ldflags} $lf %{l_fsl_libs} -lmilter

    touch milter-regex.conf

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/milter-regex \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/var/milter-regex \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl

    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.milter-regex} $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/
    %{l_shtool} install -c -m 644 \
        milter-regex.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    %{l_shtool} install -c -m 644 \
        milter-regex.conf $RPM_BUILD_ROOT%{l_prefix}/etc/milter-regex/
    %{l_shtool} install -c -m 755 \
        milter-regex $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.milter-regex} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        "%config (noreplace) %{l_prefix}/etc/milter-regex/milter-regex.conf"

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

