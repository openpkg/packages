##
##  node-opencv.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opencv      6.0.0
%define       V_opencv_snap 20161228

#   package information
Name:         node-opencv
Summary:      Node Bindings to OpenCV
URL:          https://github.com/peterbraden/node-opencv
Vendor:       Peter Braden
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      MIT
Version:      %{V_opencv}
Release:      20161228

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/node-opencv/node-opencv-%{V_opencv}-%{V_opencv_snap}.tar.xz
Patch0:       node-opencv.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, npm
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  node, OPENCV
PreReq:       node, OPENCV

%description
    This is a Node.js binding for OpenCV 2 or OpenCV 3.

%track
    prog node-opencv:release = {
        version   = %{V_opencv}
        url       = https://github.com/peterbraden/node-opencv/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog node-opencv:snapshot = {
        version   = %{V_opencv}-%{V_opencv_snap}
        url       = http://download.openpkg.org/components/versioned/node-opencv/
        regex     = node-opencv-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n node-opencv
    %patch -p0

%build
    #   build native parts
    npm run install

    #   prune source tree
    rm -f [A-Z]*
    rm -f appveyor.yml binding.gyp* index.html js_code_style.xml native_code_style.xml publish-binaries.md
    rm -rf examples smoke src test utils vagrant
    find node_modules -name test -type d -print | xargs rm -rf
    find node_modules -name example -type d -print | xargs rm -rf
    find node_modules -name examples -type d -print | xargs rm -rf
    find node_modules -name ChangeLog -type f -print | xargs rm -f
    find node_modules -name CHANGELOG.md -type f -print | xargs rm -f
    find node_modules -name README.md -type f -print | xargs rm -f
    find node_modules -name README.markdown -type f -print | xargs rm -f
    find node_modules -name Readme.md -type f -print | xargs rm -f
    find node_modules -name .npmignore -type f -print | xargs rm -f
    find node_modules -name .travis.yml -type f -print | xargs rm -f
    find node_modules -name LICENSE -type f -print | xargs rm -f
    find node_modules -name LICENSE.txt -type f -print | xargs rm -f
    find node_modules -name LICENCE -type f -print | xargs rm -f
    find node_modules -name License -type f -print | xargs rm -f
    find node_modules -name AUTHORS -type f -print | xargs rm -f
    find node_modules -name CONTRIBUTING.md -type f -print | xargs rm -f
    find node_modules -name "*.orig" -type f -print | xargs rm -f

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/opencv

    #   install package
    cp -rp * \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/opencv/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

