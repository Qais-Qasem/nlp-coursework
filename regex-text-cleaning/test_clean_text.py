from clean_text import find, remove


def test_url_stops_before_sentence_dot():
    text = "see http://www.example.edu.,https://www.example.org/courses/nlp."
    assert find("url", text) == ["http://www.example.edu", "https://www.example.org/courses/nlp"]


def test_email_and_tel():
    text = "a.b@example.com Tel:123 tel:456"
    assert find("email", text) == ["a.b@example.com"]
    assert find("tel", text) == ["Tel:123", "tel:456"]
    assert remove("tel", text) == "a.b@example.com  "


if __name__ == "__main__":
    test_url_stops_before_sentence_dot()
    test_email_and_tel()
    print("ok")
