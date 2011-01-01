##
##  go.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         go
Summary:      The Go Programming Language
URL:          http://golang.org/
Vendor:       Robert Griesemer, Rob Pike, Ken Thompson
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      20100306
Release:      20100306

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/go/go-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, make, bison, flex
PreReq:       OpenPKG, openpkg >= 20100101, gcc

%description
    This is Google's Go, a new experimental concurrent garbage-collected
    system programming language.

%track
    prog go = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/go/
        regex     = go-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n go

%build
    export GOROOT="`pwd`"
    export GOBIN="`pwd`/bin"
    export GOOS=""
    export GOARCH=""
    case "%{l_platform -t}" in
        *-freebsd* ) GOOS="freebsd" ;;
        *-linux*   ) GOOS="linux"   ;;
        *-macosx*  ) GOOS="darwin"  ;;
    esac
    case "%{l_platform -t}" in
        ix86-*  ) GOARCH="386" ;;
        amd64-* ) GOARCH="amd64" ;;
    esac
    if [ ".$GOOS" = . -o ".$GOARCH" = . ]; then
        echo "ERROR: platform not supported" 1>&2
        exit 1
    fi
    export CC="%{l_cc} %{l_cflags -O}"
    %{l_shtool} mkdir -f -p -m 755 $GOBIN
    cd src
    %{l_bash} make.bash
    ( cd $GOBIN
      for prog in *; do
          ( echo "#!/bin/sh"
            echo "GOROOT=\"%{l_prefix}/lib/go\"; export GOROOT"
            echo "GOBIN=\"%{l_prefix}/lib/go/bin\"; export GOBIN"
            echo "GOOS=\"$GOOS\"; export GOOS"
            echo "GOARCH=\"$GOARCH\"; export GOARCH"
            echo "exec %{l_prefix}/lib/go/bin/$prog \${1+\"\$@\"}"
          ) >$prog.sh
          chmod 755 $prog.sh
      done
    ) || exit $?

%install
    rm -f favicon.ico
    rm -rf doc src misc test
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/go
    ( cd bin
      for prog in *.sh; do
          %{l_shtool} install -c -m 755 \
              $prog $RPM_BUILD_ROOT%{l_prefix}/bin/`echo $prog | sed -e 's;\.sh$;;'`
          rm -f $prog
      done
    ) || exit $?
    cp -rp * $RPM_BUILD_ROOT%{l_prefix}/lib/go/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

