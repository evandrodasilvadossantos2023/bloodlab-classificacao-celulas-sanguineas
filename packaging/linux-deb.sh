#!/usr/bin/env bash
# Monta o pacote .deb a partir de dist/BloodLab. Desenvolvido por Evandro Santos.
set -euo pipefail
versao="$1"
raiz="build/deb"
rm -rf "$raiz"
mkdir -p "$raiz/DEBIAN" "$raiz/opt" "$raiz/usr/bin" "$raiz/usr/share/applications" pacote
cp -a dist/BloodLab "$raiz/opt/bloodlab"
ln -s /opt/bloodlab/BloodLab "$raiz/usr/bin/bloodlab"
cat > "$raiz/usr/share/applications/bloodlab.desktop" <<FIM
[Desktop Entry]
Type=Application
Name=BloodLab
Comment=Classificação de células sanguíneas
Exec=/opt/bloodlab/BloodLab
Categories=Science;Education;
Terminal=false
FIM
cat > "$raiz/DEBIAN/control" <<FIM
Package: bloodlab
Version: $versao
Architecture: amd64
Maintainer: Evandro Santos <evandrodasilvadossantos2023@users.noreply.github.com>
Depends: libegl1, libgl1, libxkbcommon-x11-0, libxcb-cursor0, libxcb-icccm4, libxcb-keysyms1, libxcb-image0, libxcb-render-util0, libxcb-shape0, libxcb-xinerama0, libdbus-1-3
Section: science
Priority: optional
Description: Classificação de células sanguíneas (Random Forest, SVM e CNN)
 Software acadêmico desenvolvido por Evandro Santos. Não serve para diagnóstico.
FIM
dpkg-deb --build --root-owner-group "$raiz" pacote/bloodlab_amd64.deb
