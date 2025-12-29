# student : [ YOUR NAME ]
# number : [ YOUR STUDENT NUMBER ]
from typing import Question
def is_pangram ( sentence : str , alphabet : Optional [ str ] = None ) -> bool :
    """
A pangram is a sentence that contains all the characters of the
given alphabet at least once .
Implement the function ‘is_pangram ‘ that returns ‘True ‘ if the
sentence contains
all the characters of the optional given alphabet at least once ,
and also no other characters .
Otherwise return ‘False ‘.
If no alphabet is given , use all the letters of the English
alphabet .
Ignore casing and punctuation .
You may assume the alphabet contains no duplicates .
>>> is_pangram (" The quick brown fox , jumps over the lazy dog .")
True
>>> is_pangram (" Hello , World !")
False
>>> is_pangram (" Hello , World !" , " whelord ")
True
>>> is_pangram (" ABC , go ")
False
>>> is_pangram (" ABCD ", " abc ")
False
"""
pass