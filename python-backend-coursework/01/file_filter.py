"""
Генератор фильтрует строки файла по спискам слов:
если строка содержит хотя бы одно слово из search_words
и не содержит слов из stop_words — она возвращается.
"""

from typing import Iterator, List, Union, TextIO


def filter_lines(
    file: Union[str, TextIO], search_words: List[str], stop_words: List[str]
) -> Iterator[str]:
    """
    Генератор строк из файла, удовлетворяющих условиям:
    - хотя бы одно слово из строки входит в search_words (по регистронезависимому совпадению)
    - ни одно слово из строки не входит в stop_words

    :param file: имя файла или файловый объект
    :param search_words: список слов-фильтров
    :param stop_words: список стоп-слов
    :yield: строки, прошедшие фильтрацию
    """
    search_set = {w.lower() for w in search_words}
    stop_set = {w.lower() for w in stop_words}

    def should_yield(line: str) -> bool:
        words = {w.lower() for w in line.strip().split()}
        return not bool(words & stop_set) and bool(words & search_set)

    def line_generator(fobj: TextIO) -> Iterator[str]:
        for line in fobj:
            line = line.strip()
            if line and should_yield(line):
                yield line

    if isinstance(file, str):
        with open(file, encoding="utf-8") as f:
            yield from line_generator(f)
    else:
        yield from line_generator(file)
