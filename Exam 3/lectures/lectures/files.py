'''
Files
open() - creates a file object. It can be either the file name or full path depending on where it is located 
myjournal.read() - method returns he file contents asa string. ********
myjournal.readlines() - able to read the contents of the file. Returns a LIST of strings, where the first element is the contents of the first line, the second element is the contens of the second line, and so on. 
    - returns a single line at a time, usuful when dealing wit large files wher ethe entire file contents may not fit into the available system memory

    -optiona argument that specifices the number of bytes to read from the file. fileObject.read(size) - size is the number of bytes to be read
    - each method stops reasing when the end-of-file is detected, which indicates no more data is available

file.close() closes the file, after which no more reads or writes to the file are allowed. 
    - prevents file from being reopened at any point
    use a with statement opening files to guarantee that the file is closed when no longer needed ** WITH STATEMENT WILL BE IN THE EXAM 3 AND THE PURPOSE OF IT
'''

'''
Procesing data from a file. In the lecture ***
open('myfile.txt', w)
w - write
r - read
a - append 

Difference between write and append mode
- write to a file to store data permanently
- file.write() writes a string argu,ent to a file. 
    - accepts a STRING argum,ent only. 
    - integers and floating-point values must firs tbe converted using str() i.e. f.write(str(5.75))
append. if the file does not exist, then the file is creat4ed .writes re added to the end of existing contents. 

no rw for reading and write.    IT IS R+ ON THE EXAM
rb - binary code 
'''

'''
OS module

a program needs to interact with the computer;s file system to get the size of a file or open a sfile in a different directory. 

import os

_portability_ allows for it to be used on ANY os system. 
to help reduce such errors, use os.path module

os.path.join() - concatenates the arguments using the correct path eparator for the curent operating system.
i.e path = os.path.join('subdir', 'bat_mobile.jpg')

import datetime
curr_day = datetime.date(1997, 8, 29) *** on the slideshow
'''

'''
Binary ata is not encoded into readable text
- raw byte values into readable charater. 
- programs can also access files using b


Comma seperated values (csv) fle is a simple text-based file format that uses commas to seperate data items, called fields

-csv module can be used to help read and write files in the csv format
'''


'''
import sys
sys.argv[1]
sys.argv[2] 

in terminal type like 'python3 readFile.py out.txt myOutput.txt'
'''