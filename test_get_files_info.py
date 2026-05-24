import unittest
from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):

    def test_dot(self):
        result = get_files_info('calculator', '.')
    #   self.assertEqual(result, 'Success: "." is within the working directory')

    def test_bin(self):
        result = get_files_info('calculator', '/bin')
    #   self.assertEqual(result, 'Error: Cannot list "/bin" as it is outside the permitted working directory')

    def test_parent(self):
        result = get_files_info('calculator', '../')
    #       self.assertEqual(result, 'Error: Cannot list "../" as it is outside the permitted working directory')

    def test_non_dir(self):
        result = get_files_info('calculator', 'main.py')
    #   self.assertEqual(result, 'Error: "main.py" is not a directory')



result = get_files_info('calculator', '.')
print(result)
result = get_files_info("calculator", "pkg")
print(result)
result = get_files_info('calculator', '/bin')
print(result)
result = get_files_info('calculator', '../')
print(result)
result = get_files_info('calculator', 'main.py')
print(result)
