#xoj files are gz files
timestamp=$(date +%Y-%m-%d_%H-%M)
cp ${1}.xoj ${1}_${timestamp}_bck.xoj 
mv ${1}.xoj tmp_xoj.gz
gzip -d tmp_xoj.gz
old=${2}
new=${3}
sed -i "s;$old;$new;g" tmp_xoj
gzip tmp_xoj
mv tmp_xoj.gz ${1}.xoj


