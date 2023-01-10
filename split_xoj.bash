#xoj files are gz files
# $1 xoj filename without .xoj attribute
# $2 path to folder where to store the splitted xoj
echo $1
echo $2
mkdir $2
cp ${1}.xoj tmp_xoj.gz
rm tmp_xoj # in case it hasnot been cleaned before 
gzip -d tmp_xoj.gz
python3 ${HOME}/Useful/modify-xoj/split_xoj_pages.py tmp_xoj $2
rm tmp_xoj

