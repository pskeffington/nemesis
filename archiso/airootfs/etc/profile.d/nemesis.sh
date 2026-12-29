# shellcheck shell=sh
# Start only on the disposable local live session. Leave offline mode at tty1.
if [ "$(id -un)" = nemesis ] && [ "$(tty)" = /dev/tty1 ] &&
   [ -d /run/archiso ] && [ -z "${WAYLAND_DISPLAY:-}" ] &&
   ! grep -qw 'nemesis.offline=1' /proc/cmdline; then
    export XDG_SESSION_TYPE=wayland XDG_CURRENT_DESKTOP=KDE
    export XDG_SESSION_DESKTOP=KDE DESKTOP_SESSION=plasma
    exec /usr/bin/startplasma-wayland
fi
