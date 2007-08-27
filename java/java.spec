##
##  java.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         java
Summary:      Java Tool Chain Frontend
URL:          http://www.openpkg.org/
Vendor:       OpenPKG Foundation e.V.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      OpenPKG
Version:      0
Release:      20070827

#   list of sources
Source0:      java-toolkit.sh
Source1:      java.txt
Source2:      rc.java

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    This is the frontend package for the Java tool chain. It provides
    wrapper commands for the backend implementations.

%track

%prep
    %setup -q -T -c

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/java
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE java-toolkit.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/java-toolkit
    for tool in `egrep '^[+] ' %{SOURCE java.txt} | awk '{ print $2; }'`; do
        %{l_shtool} mkln -s \
            $RPM_BUILD_ROOT%{l_prefix}/bin/java-toolkit \
            $RPM_BUILD_ROOT%{l_prefix}/bin/$tool
    done
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.java} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    cp /dev/null $RPM_BUILD_ROOT%{l_prefix}/etc/java/toolkits
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/java/toolkits'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%preun
    if [ $1 -eq 0 ]; then
        if [ ".`$RPM_INSTALL_PREFIX/bin/java-toolkit --list`" != . ]; then
            echo "ERROR: there are still backend toolkit(s) registered." 1>&2
            echo "ERROR: please unregister them first with the commands:" 1>&2
            echo "ERROR: \"$RPM_INSTALL_PREFIX/bin/java-toolkit --list\"" 1>&2
            echo "ERROR: \"$RPM_INSTALL_PREFIX/bin/java-toolkit --unregister=<platform>\"" 1>&2
            exit 1
        fi
    fi

