##
##  go15.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         go15
Summary:      The Go Programming Language
URL:          http://golang.org/
Vendor:       Robert Griesemer, Rob Pike, Ken Thompson
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Language
License:      BSD
Version:      1.5rc1
Release:      20150806

#   list of sources
Source0:      http://golang.org/dl/go%{version}.src.tar.gz
Patch0:       go15.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, make, bison, flex
PreReq:       OpenPKG, openpkg >= 20100101, gcc, x509

%description
    This is Google's Go, a new experimental concurrent garbage-collected
    system programming language.

%track
    prog go = {
        version   = %{version}
        url       = http://golang.org/dl/
        regex     = go(\d+\.\d+(?:\.\d+)?)\.src\.tar\.gz
    }

%prep
    %setup -q -n go
    %patch -p0

%build
    %{l_shtool} subst %{l_value -s -a} src/crypto/x509/root_unix.go
    export GOROOT="`pwd`"
    export GOBIN="`pwd`/bin"
    export GOOS=""
    export GOARCH=""
    export GOROOT_BOOTSTRAP="%{l_prefix}/lib/go"
    export GOROOT_FINAL="%{l_prefix}/lib/go15"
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
    mkdir bin-tmp
    ( echo "#!/bin/sh"
      echo "exec %{l_cc} %{l_cflags -O} \${1+\"\$@\"}"
    ) >bin-tmp/cc
    chmod a+x bin-tmp/cc
    export CC="`pwd`/bin-tmp/cc"
    %{l_shtool} mkdir -f -p -m 755 $GOBIN
    cd src
    %{l_bash} make.bash
    cd ..
    rm -rf bin-tmp

%install
    rm -f favicon.ico
    rm -rf doc misc test
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/go15
    cp -rp * $RPM_BUILD_ROOT%{l_prefix}/lib/go15/
    for prg in go gofmt; do
        ( echo "#!/bin/sh"
          echo "exec %{l_prefix}/lib/go15/bin/$prg \${1+\"\$@\"}"
        ) >$prg
        %{l_shtool} install -c -m 755 \
            $prg $RPM_BUILD_ROOT%{l_prefix}/bin/${prg}15
    done
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

