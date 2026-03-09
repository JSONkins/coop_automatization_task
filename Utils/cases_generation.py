def get_test_data():
    browsers = ["chromium", "firefox", "webkit"]
    languages = ["ee", "ru", "en"]
    params = []
    ids = []
    for lang in languages:
        for browser in browsers:
            params.append((browser, lang))
            ids.append(f"{browser}_{lang}")
    return params, ids