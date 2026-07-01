import itertools

from src.display.format import Format
from src.display.list_item import ListItem
from src.display.text_item import TextItem
from src.lib.words import Word, Words


if __name__ == "__main_":
    _words: dict[str: Word] = Words().populate()
    words: list[Word] = [w for w in _words.all_words()]

    format = Format()
    l = ListItem(line=0, items=words[:10])

    format.add_list(l)

    format.draw()


if __name__ == "__main__":
    word_length = 5

    words: dict[str: Word] = Words().populate()
    n_letter_words = words.find_all_words_of_length(word_length)
    average_probability = words.find_average_probability_at_length(word_length)

    batch = []
    for word in n_letter_words:
        if (word.probability() > average_probability * 0):
            batch.append(word)

    chosen_word = words.choose_random(batch=batch)
    chosen_tiles = chosen_word._tiles

    chosen_words = [w.word for w in words.find_words_by_tiles(chosen_tiles).__iter__()]
    found_words = []
    total_words = len(chosen_words)
    incorrect_guesses = 0

    format = Format()
    #correct_l = TextItem(0, f"{chosen_word.tiles} - {words_found}/{total_words}")
    correct_l = TextItem(
        line=0, 
        text="{} - {}/{}", 
        chosen_word=chosen_word.tiles, 
        words_found=len(found_words), 
        total_words=total_words
    )
    incorrect_l = TextItem(
        line=1, 
        text="Incorrect Guesses: {}/5",
        incorrect_guesses=incorrect_guesses
    )
    guessed_l = TextItem(
        line=3,
        text="Guessed Words: {}",
        guessed_words=""
    )
    last_guess_l = TextItem(
        line=4,
        text="Last Guess: {}",
        last_guess=""
    )

    guess_l = TextItem(line=6, text="{}> ", prompt="Guess a word")

    # Add game lines
    format.add_dynamic_item("correct", correct_l)
    format.add_dynamic_item("incorrect", incorrect_l)
    format.add_dynamic_item("guessed", guessed_l)
    format.add_dynamic_item("last_guess", last_guess_l)
    format.add_dynamic_input("guess", guess_l)

    # Don't return inputs, because we will call many times
    format.draw(return_inputs=False)

    while len(found_words) < total_words:
        guess = format.reinput()[0]  # first index is guess

        while len(guess) != word_length:
            # give up case
            if len(guess) == 0:
                guess_l.update_value("prompt", "Quit? (y/n)")
                is_quitting = format.reinput()[0].lower()
                
                if is_quitting == 'y':
                    # hack in a fail condition
                    incorrect_guesses = 4
                    break
                guess_l.update_value("prompt", "Guess a word")
            else:
                guess = format.reinput()[0]

        if (guess in chosen_words):
            chosen_words.remove(guess)
            found_words.append(guess)

            correct_l.update_value("words_found", len(found_words))
            guessed_l.update_value("guessed_words", ", ".join(found_words))
            format.redraw("correct", "guessed")
        else:
            incorrect_guesses += 1

            incorrect_l.update_value("incorrect_guesses", incorrect_guesses)
            format.redraw("incorrect")

        if incorrect_guesses >= 5:
            break

        last_guess_l.update_value("last_guess", guess)
        format.redraw("last_guess")
    else:
        print("Well Done!")
        exit(0)

    print("\nMissed words:")
    for word in chosen_words:
        print(word)

