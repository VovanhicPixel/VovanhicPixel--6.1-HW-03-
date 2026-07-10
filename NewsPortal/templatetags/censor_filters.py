from django import template
import re

register = template.Library()

BAD_WORDS = ['бегать', 'постепенно', 'увеличивайте', 'повысить']

@register.filter(name='censor')
def censor(text):
    print("--- РАБОТАЕТ НОВЫЙ ФИЛЬТР CENSOR ---")
    if not isinstance(text, str):
        return text
    if not text or not BAD_WORDS:
        return text

    def replace_word(match):
        word = match.group(0)
        if len(word) <= 1:
            return word
        # Возвращаем первую букву + звёздочки вместо остальных букв
        return word[0] + '*' * (len(word) - 1)

    pattern = r'\b(' + '|'.join(re.escape(word) for word in BAD_WORDS) + r')\b'
    return re.sub(pattern, replace_word, text, flags=re.IGNORECASE)
