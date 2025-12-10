def get_num_words(text):
    return len(text.split())

def get_char_counts(text):
    result = dict()

    for char in text:
        char = char.lower()
        if char not in result:
            result[char] = 1
        else:
            result[char] = result[char] + 1

    return result

def sorted_char_counts(count_dict):
    sorted_dict_list = list()
    for key in count_dict:
        sorted_dict_list.append(dict(char=key, num=count_dict[key]))

    sorted_dict_list.sort(key=lambda x:x["num"])
    return sorted_dict_list[::-1]
