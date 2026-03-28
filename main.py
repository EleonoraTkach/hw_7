import requests
import re
from bs4 import BeautifulSoup

def count_word(word_list,words_to_count):
    for word in word_list:
        if word in words_to_count:
            words_to_count[word] += 1

def get_text_from_content_tags(url, words_to_count):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    content_tags = soup.find_all(['div','title', 'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'span', 'article', 'section'])

    for tag in content_tags:
        word_list = re.findall(r'\b\w+\b', tag.get_text().lower())
        count_word(word_list,words_to_count)

    for tag in soup.find_all(title=True):
        word_list = re.findall(r'\b\w+\b', tag['title'].lower())
        count_word(word_list, words_to_count)

def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    words_to_count = {}
    with open(words_file, 'r') as file:
        for line in file:
            word = line.strip()
            if word:
                words_to_count[word.lower()] = 0

    get_text_from_content_tags(url, words_to_count)
    print(words_to_count)

if __name__ == "__main__":
    main()