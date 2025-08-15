import sys
import urllib.request
from html.parser import HTMLParser

try:
    import StrAnaPalind as sap
    from regexs import regexs as rx
except ModuleNotFoundError as mnf:
    print(f"{mnf.msg}!")
    print("Gracefully exiting program!")
    exit(1)

class HtmlParser(HTMLParser):
    """
        HTML Parser will read from the feed and will act as per individual input
    """
    def __init__(self, *, convert_charrefs: bool = True) -> None:
        super().__init__(convert_charrefs=convert_charrefs)
        self.words: set = set()
    
    def handle_starttag(self, tag, attrs) -> None:
        pass

    def handle_endtag(self, tag) -> None:
        pass

    def handle_data(self, data) -> None:
        # regex for word
        word_re = rx.WORD.value
        # regex search and store all words from feed
        self.words.update(word_re.findall(data))

    def handle_comment(self, data) -> None:
        pass

def crawl_page(url: str) -> str:
    """
        Function will crawl the webpage and will return html string
    """
    html_page: str = ""
    try:
        with urllib.request.urlopen(url=url) as page:
            html_page = page.read().decode()
    except UnicodeDecodeError as ude:
        print("Decode Error: ", ude.reason)
        print("Gracefully exiting program!")
        exit(1)
    except ValueError as ve:
        print("Exception: ", ve.args)
        print("Gracefully exiting program!")
        exit(1)
    return html_page

def get_HTML_data(html_page: str) -> set:
    """
        Function will parse crawled html page and return all the words
    """
    html_parser = HtmlParser()
    html_parser.feed(html_page)
    return html_parser.words

def main() -> int:
    url: str = sys.argv[1]
    # crawl url
    html_page: str = crawl_page(url=url)
    
    # get words from html page
    words: set = get_HTML_data(html_page=html_page)
    
    print("================== Anagrams ==================")
    anagram_obj: sap.Anagram = sap.Anagram(words=words)
    print(anagram_obj.get_anagrams())
    anagram_obj.write_to_file("anagrams.txt")
    
    print("\n\n================== Palindromes ==================")
    palidrome_obj: sap.Palindromes = sap.Palindromes(words=words)
    print(palidrome_obj.get_palindromes())
    palidrome_obj.write_to_file("palindromes.txt")
    
    return 0

if __name__ == "__main__":
    main()