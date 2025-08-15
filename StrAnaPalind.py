import collections
from typing import Union

class MyString(object):
    
    # parameterised constructor
    def __init__(self, inp: str) -> None:
        try:
            if type(inp) not in [str, MyString]:
                raise ValueError
            self.inp: str = inp
        
        except ValueError:
            print("Non string value was supplied!")
            print("Assigning empty string value")
            self.inp: str = ""

    # return instance of input string as MyString object [extending `object` methods]
    def __str__(self) -> str:
        return str(self.inp)
    
    def append(self, a: str) -> str:
        '''
        Method to append an input string to the MyStringClass instance.
        Returns a string object as output.
        '''
        
        apstr: str = self.inp
        apstr += str(a)
        return apstr

    def mirror(self) -> str:
        '''
        Method to return the mirror of the MyStringClass instance.
        Returns a string object as output.
        '''
        
        return self.inp[::-1]
        """
        strmirror: str = ""
        mirrorLetters: dict = {
            'A': 'A', 'H': 'H', 'I': 'I', 'M': 'M', 'O': 'O', 'T': 'T', 'U': 'U', 'V': 'V', 'W': 'W', 'X':'X', 'Y': 'Y',
            'b': 'd', 'd': 'b', 'i': 'i', 'm': 'm', 'o': 'o', 'p': 'q', 'q': 'p', 'v': 'v', 'w': 'w', 'x': 'x'
        }
        try:
            for c in self.inp:
                if c in mirrorLetters.keys():
                    strmirror += mirrorLetters[c]
                    continue
                strmirror += c
        except IndexError:
            print("Index error!")
            print("Skipping operation")
            return ""
        except KeyError:
            print("Invalid Key!")
            print("Skipping operation")
            return ""
        return strmirror
        """
        

    def remove_substring(self, subst: str) -> str:
        '''
        Method to remove a substring from the MyStringClass instance.
        Returns a string object as output.
        '''

        rmsubstr: str = self.inp
        return rmsubstr.replace(subst, "")

    def read_from_file(self, filename: str):
        '''Method to read text from a file and return it as a MyStringClass object.'''

        try:
            with open(filename, 'r') as fp:
                self.inp = fp.read()
        except FileNotFoundError:
            print("File not found!")
            print("Skipping operation")
            return self
        except PermissionError:
            print("No permission for the file!")
            print("Skipping the operation")
            return self
        return MyString(self.inp)

    def write_to_file(self, filename: str) -> bool:
        '''Method to write the value of a MyStringClass instance to a file.'''

        try:
            with open(filename, 'w') as fp:
                fp.write(self.inp)
        except PermissionError:
            print("No permission for the file!")
            print("Skipping the operation")
            return False
        return True

class Anagram(MyString):

    def __init__(self, inp: Union[MyString, str, set] = "", words: set = set()) -> None:
        super().__init__(inp)
        self.words: set = words
        self.inp: set[tuple]

    def get_anagrams(self) -> set[tuple]:
        '''Returns all anagrams of a given word in the form of a list'''

        anagrams: set[tuple] = set()

        # Bubble iteration over all the words to find anagrams from within
        for word1 in self.words:
            for word2 in self.words:
                if (
                    collections.Counter(word1) == collections.Counter(word2)
                    and word1 != word2
                ):
                    anagrams.add(tuple([word1, word2]))
        self.inp = str(anagrams)
        return anagrams

    # extending base call functionality to save data to file
    def write_to_file(self, filename: str) -> bool:
        return super().write_to_file(filename)
    
class Palindromes(MyString):

    '''Class to store and process palindromes. 
       It should accept one input argument supposedly a string "value"
       and return a valid constructed Palindrome object if the input "value"
       is a palindrome.
       Note: does not accept words that are not palindromes. Should raise exceptions
    '''
    def __init__(self, inp: Union[MyString, str, set] = "", words: set = set()) -> None:
        self.words = words
        self.inp: set[tuple]
        
    def get_palindromes(self) -> set[tuple]:
        
        palindromes: set[tuple] = set()

        # Bubble iteration over all the words to find palindromes from within
        for word1 in self.words:
            # Assign to self.inp to use mirror functionality of base class
            self.inp = word1
            for word2 in self.words:
                try:
                    if self.mirror() != word2:
                        # Raise exception for non palindrome words
                        raise ValueError
                    palindromes.add(tuple([word1, word2]))
                except ValueError:
                    # do not store non palindrome words
                    continue
        self.inp = str(palindromes)
        return palindromes

    # extending base call functionality to save data to file
    def write_to_file(self, filename: str) -> bool:
        return super().write_to_file(filename)
