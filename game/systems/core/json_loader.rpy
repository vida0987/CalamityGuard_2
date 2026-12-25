# Reading data files such as items.json and test_cards.json.
init -10 python:
    def read_data_file(filename):
        with renpy.open_file(filename, encoding="utf-8-sig") as data_file:
            return data_file.read()

    def parse_json(source, filename):
        # Mistakes stop the game with the file, line and cause.
        import builtins
        import json

        def own_list(value):
            # Inside Ren'Py, "list" is its own type, so plain lists from json are converted.
            return list(value) if isinstance(value, builtins.list) else value

        def no_duplicates(pairs):
            keys = [key for key, value in pairs]
            for key in keys:
                if keys.count(key) > 1:
                    raise Exception("%s: '%s' bị khai báo hai lần." % (filename, key))
            return dict((key, own_list(value)) for key, value in pairs)

        try:
            return own_list(json.loads(source, object_pairs_hook=no_duplicates))
        except json.JSONDecodeError as error:
            raise Exception("%s: sai cú pháp ở dòng %d, cột %d (%s)." % (filename, error.lineno, error.colno, error.msg))
