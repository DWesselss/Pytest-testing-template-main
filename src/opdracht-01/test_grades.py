from grades import is_sufficient, calculate_average, highest_grade, count_sufficient


# VOORBEELD - Deze test is al ingevuld om te laten zien hoe het werkt
def test_voorbeeld_is_sufficient_geeft_true_bij_zeven():

    assert is_sufficient(7) is True


def test_is_sufficient_geeft_false_bij_vier():
    assert is_sufficient(4.0) is False


def test_is_sufficient_geeft_true_bij_precies_55():
    assert is_sufficient(5.5) is True


def test_calculate_average_berekent_gemiddelde():
    assert calculate_average([6.0, 8.0]) == 7.0


def test_calculate_average_geeft_nul_bij_lege_lijst():
    assert calculate_average([]) == 0.0


def test_highest_grade_vindt_hoogste_cijfer():
    assert highest_grade([5.0, 9.0, 7.0]) == 9.0


def test_highest_grade_geeft_none_bij_lege_lijst():
    assert highest_grade([]) is None


def test_count_sufficient_telt_voldoendes():
    assert count_sufficient([4.0, 6.0, 8.0, 5.0]) == 2
