##
##  java-jdkfake.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         java-jdkfake
Summary:      Java Development Kit (JDK) Standard Edition
URL:          http://java.sun.com/javase/
Vendor:       Sun Microsystems, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      Open Source
Version:      0
Release:      20090922

#   list of sources

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
PreReq:       java
Provides:     JAVA-JDK

%description
    This is a fake package for the Sun Java Standard Edition. This
    package does nothing except providing the virtual OpenPKG RPM
    package "JAVA-JDK".

%track

%prep
    %setup -q -T -c

%build

%install
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        ( echo "This package just provides the virtual package \"JAVA-JDK\"".
          echo "In order to work, you now have to manually register and activate"
          echo "your external Sun Java Standard Edition JDK via:"
          echo "    \$ $RPM_INSTALL_PREFIX/bin/java-toolkit --register=sun-jdk-0.0:/path/to/external/jdk"
          echo "    \$ $RPM_INSTALL_PREFIX/bin/java-toolkit --activate=sun-jdk-0.0"
        ) | %{l_rpmtool} msg -b -t notice
    fi

