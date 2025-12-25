def get_word_count(file_content):
    words = file_content.split()
    return len(words)


def get_stats(file_content):
    stats_dict = {}
    for char in file_content:
        lowered = char.lower()
        if lowered in stats_dict:
            stats_dict[lowered] += 1
        else:
            stats_dict[lowered] = 1
    return stats_dict


# .sort() helper function
def sort_on(items):
    return items["num"]


def get_sorted_stats(stats):
    # from dict to list of dicts
    list_of_dict = []
    for key in stats:
        # if key.isalpha():
        list_of_dict.append({"char": key, "num": stats[key]})
    # sort list of dict
    list_of_dict.sort(reverse=True, key=sort_on)
    return list_of_dict
