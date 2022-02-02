#xoj files are gz files
cp ${1}.xoj tmp_xoj.gz
gzip -d tmp_xoj.gz
emacs tmp_xoj
rm tmp_xoj
