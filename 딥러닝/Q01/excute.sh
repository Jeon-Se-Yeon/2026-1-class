for var in {1..32}
do
    tmp=$(printf ".\\Q01_%02d.py" $var)
    echo $tmp
    python3 $tmp
    echo ""
done