import unittest
from main import app


class FlaskTest(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_two_roots(self):

        response = self.app.post('/', data={
            'a': '1',
            'b': '-3',
            'c': '2'
        })

        text = response.data.decode('utf-8')

        self.assertIn('x1 = 2', text)
        self.assertIn('x2 = 1', text)

    def test_one_root(self):

        response = self.app.post(data={
            'a': '1',
            'b': '2',
            'c': '1'
        })

        text = response.data.decode('utf-8')

        self.assertIn('x = -1', text)

    def test_b_zero(self):

        response = self.app.post(data={
            'a': '1',
            'b': '0',
            'c': '0'
        })

        text = response.data.decode('utf-8')

        self.assertIn('x = 0', text)

    def test_no_roots(self):

        response = self.app.post(data={
            'a': '1',
            'b': '1',
            'c': '1'
        })

        text = response.data.decode('utf-8')

        self.assertIn('Корней нет', text)

    def test_a_zero(self):

        response = self.app.post(data={
            'a': '0',
            'b': '5',
            'c': '2'
        })

        text = response.data.decode('utf-8')

        self.assertIn(
            'Коэффициент a не должен быть равен 0',
            text
        )

    def test_invalid_input(self):

        response = self.app.post(data={
            'a': 'abc',
            'b': '2',
            'c': '1'
        })

        text = response.data.decode('utf-8')

        self.assertIn(
            'Ошибка ввода данных',
            text
        )


if __name__ == '__main__':
    unittest.main()