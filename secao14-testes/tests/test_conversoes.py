"""Roda os doctests junto com os outros testes."""

import doctest
import unittest

from aplicacao import conversoes


def load_tests(
    loader: unittest.TestLoader, testes: unittest.TestSuite, padrao: str | None
) -> unittest.TestSuite:
    """Acrescenta os doctests aos testes encontrados pelo unittest."""
    testes.addTests(doctest.DocTestSuite(conversoes))
    return testes
