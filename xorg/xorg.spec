##
##  xorg.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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

#   FIXME: rse: BUG: with_shared=yes doesn't build?
#   FIXME: rse: BUG: although build proceeds, some parts fail to build!
#   FIXME: rse: PORTABILITY: until now only tested under FreeBSD 4
#   FIXME: rse: COSMETICS: etc/fonts/* -> etc/xorg/*
#   FIXME: rse: COSMETICS: redefinitions with .cf files due to our host.def

#   package information
Name:         xorg
Summary:      X Window System
URL:          http://www.x.org/
Vendor:       The X.Org Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        X11
License:      X11
Version:      6.8.0
Release:      20040917

#   package options
%option       with_static  yes
%option       with_shared  no

#   list of sources
Source0:      ftp://www.x.org/pub/X11R%{version}/tars/X11R%{version}-src1.tar.gz
Source1:      ftp://www.x.org/pub/X11R%{version}/tars/X11R%{version}-src2.tar.gz
Source2:      ftp://www.x.org/pub/X11R%{version}/tars/X11R%{version}-src3.tar.gz
Patch0:       xorg.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, bison, flex
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  freetype, fontconfig, expat, zlib, png
PreReq:       freetype, fontconfig, expat, zlib, png
AutoReq:      no
AutoReqProv:  no

%description
    X11 is the freely redistributable open-source implementation from
    X.Org Foundation of the X Window System. X11 runs primarily on
    Unix and Unix-like operating systems. X11 provides a client/server
    interface between display hardware (the mouse, keyboard, and
    video displays) and the desktop environment while also providing
    both the windowing infrastructure and a standardized application
    interface (API). X11 is platform-independent, network-transparent
    and extensible. X11 is the technology underlying modern desktop
    environments like GNOME/Gtk and KDE/Qt.

    THIS PACKAGE CONSISTS OF THE X11 LIBRARY AND CLIENT PARTS ONLY.
    THERE IS NO SERVER PART CONTAINED DUE TO HARDWARE DEPENDENCIES.
    USE YOUR VENDOR-SUPPLIED X11 IMPLEMENTATION FOR THE SERVER PART.

%track
    prog xorg = {
        comment   = "tho: 17.09.04: There are still no tar files for 6.8.1"
        version   = %{version}
        url       = http://freedesktop.org/~xorg/
        regex     = Release.(__VER__)
    }

%prep
    %setup -q -c
    %setup -q -D -T -a 1
    %setup -q -D -T -a 2
    %patch -p0

%build
    cd xc || exit $?

    #   reduce warning messages a little bit because
    #   we are just packaging and not developing.
    %{l_shtool} subst \
        -e 's;-ansi;;g' \
        -e 's;-pedantic;;g' \
        -e 's;-W[^ ][^,][^ ]*;;g' \
        config/cf/*.cf

    #   configure package
    #   (see xc/config/cf/README for details)
    ( #   select what to build
      echo "#define BuildServer                    NO"
      echo "#define BuildServersOnly               NO"
      echo "#define BuildLBX                       NO"
      echo "#define BuildDocs                      NO"
      echo "#define BuildLibraries                 YES"
      echo "#define BuildGLXLibrary                YES"
      echo "#define BuildXF86VidModeExt            NO"
      echo "#define XF86Server                     NO"
      echo "#define XnestServer                    NO"
      echo "#define XVirtualFramebufferServer      NO"
      echo "#define XprtServer                     NO"
      echo "#define XF86CardDrivers                /**/"
      echo "#define XInputDrivers                  /**/"
      echo "#define BuildFontServer                NO"
      echo "#define BuildSpeedo                    NO"
      echo "#define BuildType1                     NO"
      echo "#define BuildCID                       NO"
      echo "#define BuildFreeType                  NO"
      echo "#define BuildXTrueType                 NO"
      echo "#define BuildFonts                     NO"
      echo "#define BuildLinuxDocText              NO"
      echo "#define BuildLinuxDocHtml              NO"
      echo "#define BuildLinuxDocPS                NO"
      echo "#define BuildXAudio                    NO"
      echo "#define BuildXAServer                  NO"
      echo "#define BuildMiscDocs                  NO"
      echo "#define BuildSpecsDocs                 NO"
      echo "#define BuildAllSpecsDocs              NO"
      echo "#define InstallMiscManPages            NO"

      #   select how to build
      echo "#define HasGnuMake                     NO"
      echo "#define MakeCmd                        %{l_make} %{l_mflags}"
      echo "#undef  HasGcc                         "
      echo "#define HasGcc                         YES"
      echo "#undef  HasGcc2                        "
      echo "#define HasGcc2                        NO"
      echo "#undef  HasSunC                        "
      echo "#define HasSunC                        NO"
      echo "#undef  CcCmd                          "
      echo "#define CcCmd                          %{l_cc} %{l_cflags}"
      echo "#undef  CppCmd                         "
      echo "#define CppCmd                         %{l_cc} %{l_cflags} -E"
      echo "#undef  PreProcessCmd                  "
      echo "#define PreProcessCmd                  %{l_cc} %{l_cflags} -E"
      echo "#undef  CplusplusCmd                   "
      echo "#define CplusplusCmd                   %{l_cxx} %{l_cxxflags}"
      echo "#define StandardIncludes               %{l_cppflags}"
      echo "#define ExtraLibraries                 %{l_ldflags}"
      echo "#define CrossCompiling                 NO"
      echo "#define PositionIndependentCFlags      -fPIC"
      echo "#define HasSgmlFmt                     NO"
      echo "#define HasGlide2                      NO"
      echo "#define HasGlide3                      NO"
      echo "#define HasZlib                        YES"
      echo "#define HasLibpng                      YES"
      echo "#define LibpngLibDir                   %{l_prefix}/lib"
      echo "#define LibpngIncDir                   %{l_prefix}/include"
      echo "#define GzipFontCompression            YES"
      echo "#define GzipCmd                        %{l_gzip}"
      echo "#define LocalThreads                   NO"
      echo "#define HasFontconfig                  NO" # FIXME
      echo "#define HasFreetype2                   NO" # FIXME
      echo "#define HasExpat                       NO" # FIXME
      echo "#define ExpatLibDir                    %{l_prefix}/lib"
      echo "#define ExpatIncDir                    %{l_prefix}/include"

      #   select how to install
      echo "#define NothingOutsideProjectRoot      YES"
      echo "#define ProjectRoot                    %{l_prefix}"
      echo "#define EtcX11Directory                ProjectRoot/etc/xorg"
      echo "#define ConfigDir                      ProjectRoot/etc/xorg"
      echo "#define BinDir                         ProjectRoot/libexec/xorg"
      echo "#define IncRoot                        ProjectRoot/include/xorg"
      echo "#define ShLibDir                       ProjectRoot/lib/xorg/shared"
      echo "#define UsrLibDir                      ProjectRoot/lib/xorg/static"
      echo "#define LibDir                         ProjectRoot/lib/xorg/X11"
      echo "#define VarDirectory                   ProjectRoot/var/xorg"
      echo "#define XFileSearchPathDefault         ProjectRoot/share/xorg/ad"
      echo "#define UseSeparateConfDir             YES"
      echo "#define InstallJapaneseDocs            NO"
      echo "#define InstallXinitConfig             NO"
      echo "#define InstallXdmConfig               NO"
      echo "#define InstallFSConfig                NO"
      echo "#define InstallAppDefFiles             NO"
      echo "#define CompressManPages               NO"
      echo "#define ExpandManNames                 NO"

      #   select static/shared library support
      l_shared=NO
      l_static=NO
%if "%{with_shared}" == "yes"
      l_shared=YES
%endif
%if "%{with_static}" == "yes"
      l_static=YES
%endif
      echo "#define ForceNormalLib                 YES"
      echo "#define SeparateSharedCompile          NO"
      echo "#define HasSharedLibraries             ${l_shared}"
      echo "#define SharedLibFS                    ${l_shared}"
      echo "#define SharedLibICE                   ${l_shared}"
      echo "#define SharedLibPex                   ${l_shared}"
      echo "#define SharedLibPhigs                 ${l_shared}"
      echo "#define SharedLibSM                    ${l_shared}"
      echo "#define SharedLibX11                   ${l_shared}"
      echo "#define SharedLibXau                   ${l_shared}"
      echo "#define SharedLibXaw                   ${l_shared}"
      echo "#define SharedLibXdmcp                 ${l_shared}"
      echo "#define SharedLibXext                  ${l_shared}"
      echo "#define SharedLibXi                    ${l_shared}"
      echo "#define SharedLibXie                   ${l_shared}"
      echo "#define SharedLibXmu                   ${l_shared}"
      echo "#define SharedLibXt                    ${l_shared}"
      echo "#define SharedLibXtst                  ${l_shared}"
      echo "#define SharedLibXag                   ${l_shared}"
      echo "#define SharedOldX                     NO"
      echo "#define NormalLibFS                    ${l_static}"
      echo "#define NormalLibICE                   ${l_static}"
      echo "#define NormalLibPex                   ${l_static}"
      echo "#define NormalLibPhigs                 ${l_static}"
      echo "#define NormalLibSM                    ${l_static}"
      echo "#define NormalLibX11                   ${l_static}"
      echo "#define NormalLibXau                   ${l_static}"
      echo "#define NormalLibXaw                   ${l_static}"
      echo "#define NormalLibXdmcp                 ${l_static}"
      echo "#define NormalLibXext                  ${l_static}"
      echo "#define NormalLibXi                    ${l_static}"
      echo "#define NormalLibXie                   ${l_static}"
      echo "#define NormalLibXmu                   ${l_static}"
      echo "#define NormalLibXt                    ${l_static}"
      echo "#define NormalLibXtst                  ${l_static}"
      echo "#define NormalLibXag                   ${l_static}"
      echo "#define NormalOldX                     NO"
      echo "#define IncludeSharedObjectInNormalLib NO"

      #   set branding
      echo "#define XtErrorPrefix                  X.Org/OpenPKG"
      echo "#define XtWarningPrefix                X.Org/OpenPKG"
    ) >>config/cf/host.def

    #   build package
    %{l_make} %{l_mflags} \
        BOOTSTRAPCFLAGS="%{l_cflags -O}" \
        WORLDOPTS="" \
        World

%install
    rm -rf $RPM_BUILD_ROOT

    #   install package
    ( cd xc
      %{l_make} %{l_mflags} \
          DESTDIR=$RPM_BUILD_ROOT \
          install install.man
    ) || exit $?

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

