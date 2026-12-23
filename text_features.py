STOPWORDS = {"ال", "ابو", "ام", "بن"}
def name_words(names):
    """One word per row, without the attached article and without stopwords."""
    words = names.str.split().explode().dropna()
    attached = words.str.startswith("ال") & (words.str.len() >= 4) & (words != "الله")
    words = words.where(~attached, words.str[2:])
    return words[~words.isin(STOPWORDS)]
