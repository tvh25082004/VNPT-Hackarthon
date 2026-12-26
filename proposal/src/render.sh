# each conversion gets its own LibreOffice profile so they can run at once
for f in "$@"; do ( /Applications/LibreOffice.app/Contents/MacOS/soffice -env:UserInstallation=file://$PWD/lo_${f%.*} --headless --convert-to pdf "$f" >/dev/null 2>&1; ls "${f%.*}.pdf" ) & done; wait
