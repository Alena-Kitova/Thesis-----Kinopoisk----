from Thesis_Kinopoisk.Pages.ui_kinopoisk import UIKinopoisk
import pytest
import allure


@allure.feature("Поиск фильмов")
@pytest.mark.ui
class TestUIKinopoiskSearch:

    @allure.title("Поиск на Кириллице")
    @allure.story("UI")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cyrillic_search(self, kinopoisk_page: UIKinopoisk):
        with allure.step("Поиск фильма с названием 'Царство'"):
            kinopoisk_page.search("Царство")

        with allure.step("Ожидание результатов поиска"):
            results = kinopoisk_page.get_search_results()

        with allure.step("Проверка результатов поиска"):
            print(f"Найдено элементов: {len(results)}")
            assert len(results) > 0

    @allure.title("Поиск на Латинице")
    @allure.story("UI")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_latin_text(self, kinopoisk_page: UIKinopoisk):
        with allure.step("Поиск фильма с названием 'Kingdom'"):
            kinopoisk_page.search("Kingdom")

        with allure.step("Ожидание результатов поиска"):
            results = kinopoisk_page.get_search_results()

        with allure.step("Проверка результатов поиска"):
            print(f"Найдено элементов: {len(results)}")
            assert len(results) > 0

    @allure.title("Поиск по году выхода фильма")
    @allure.story("UI")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_by_year(self, kinopoisk_page: UIKinopoisk):
        with allure.step("Поиск фильма по году '2012'"):
            kinopoisk_page.search("2012")

        with allure.step("Ожидание результатов поиска"):
            results = kinopoisk_page.get_search_results()

        with allure.step("Проверка результатов поиска"):
            with allure.step("Проверка результатов поиска"):
                print(f"Найдено элементов: {len(results)}")
                assert len(results) > 0

    @allure.title("Поиск фильма с иероглифами")
    @allure.story("UI")
    @allure.severity(allure.severity_level.NORMAL)
    def test_hieroglyphs_text(self, kinopoisk_page: UIKinopoisk):
        query = "三國"

        with allure.step(f"Поиск фильма с названием '{query}'"):
            kinopoisk_page.search(query)

        with allure.step("Ожидание результатов поиска"):
            results = kinopoisk_page.get_search_results()

        with allure.step("Проверка результатов поиска"):
            assert len(results) > 0

    @allure.title("Поиск по части названия")
    @allure.story("UI")
    @allure.severity(allure.severity_level.MINOR)
    def test_partial_search(self, kinopoisk_page: UIKinopoisk):
        query = "King"
        with allure.step(f"Поиск фильма по части названия '{query}'"):
            kinopoisk_page.search(query)

        with allure.step("Ожидание результатов поиска"):
            results = kinopoisk_page.get_search_results()

        with (allure.step("Проверка результатов поиска")):
            print(f"Найдено элементов: {len(results)}")
            assert len(results) > 0

    @allure.title("Поиск с пустым запросом")
    @allure.story("UI")
    @allure.severity(allure.severity_level.NORMAL)
    def test_empty_search(self, kinopoisk_page: UIKinopoisk):
        with allure.step("Выполнить поиск с пустым запросом"):
                kinopoisk_page.search("")

        with allure.step("Проверить наличие кнопок 'Случайный фильм' "
                         "или 'Навигатор по лучшим фильмам'"):
            random_movie_buttons = kinopoisk_page.get_random_movie_buttons()
            assert random_movie_buttons, "Кнопки не найдены"
            button_texts = [button.text for button in random_movie_buttons]

            expected_texts = ["Случайный фильм", "Навигатор по лучшим фильмам"]

            assert any(any(expected_text in text
                           for expected_text in expected_texts)
                       for text in button_texts), \
                (f"Ожидаемые кнопки {expected_texts} "
                 f"не найдены среди текстов: {button_texts}")
