#!/bin/sh

clear
gcc main.c -o fs
./fs -create

for i in `seq 1 3`
do
    truncate -s 1030 "test$i"
    ./fs -copy_in "test$i"
done




echo; echo "KATALOG"
./fs -show


echo; echo "INFO"
./fs -info




echo
./fs -del_file test2


echo
./fs -info



echo "87562895769348653498564865239" > "test_short"
./fs -copy_in test_short



truncate -s 5000 "test_Long"
./fs -copy_in test_Long



echo
./fs -info


echo; echo "KATALOG"
./fs -show




rm test*

