#!/bin/sh
##
##  winesetup -- Wine setup utility for users
##

l_prefix="@l_prefix@"

#   create important directory structure under $HOME/.wine
umask 022
for dir in \
    "$HOME/.wine" \
    "$HOME/.wine/c_drive" \
    "$HOME/.wine/c_drive/Windows" \
    "$HOME/.wine/c_drive/Windows/Fonts" \
    "$HOME/.wine/c_drive/Windows/Start Menu" \
    "$HOME/.wine/c_drive/Windows/Start Menu/Programs" \
    "$HOME/.wine/c_drive/Windows/System" \
    "$HOME/.wine/c_drive/Windows/System32" \
    "$HOME/.wine/c_drive/Windows/Temp" \
    "$HOME/.wine/c_drive/Program Files" \
    "$HOME/.wine/c_drive/Program Files/Common Files"; \
do
    if [ ! -d "$dir" ]; then
        echo "++ creating directory \"$dir\""
        mkdir "$dir"
    fi
done

#   install important configuration files into $HOME/.wine
if [ ! -f "$HOME/.wine/system.ini" ]; then
    echo "++ creating file \"$HOME/.wine/system.ini\""
    cp $l_prefix/share/wine/system.ini $HOME/.wine/system.ini
fi
if [ ! -f "$HOME/.wine/win.ini" ]; then
    echo "++ creating file \"$HOME/.wine/win.ini\""
    cp $l_prefix/share/wine/win.ini $HOME/.wine/win.ini
fi
if [ ! -f "$HOME/.wine/generic.ppd" ]; then
    echo "++ creating file \"$HOME/.wine/generic.ppd\""
    cp $l_prefix/share/wine/generic.ppd $HOME/.wine/generic.ppd
fi
if [ ! -f "$HOME/.wine/config" ]; then
    echo "++ creating file \"$HOME/.wine/config\""
    cp $l_prefix/share/wine/config $HOME/.wine/config
fi

