import unittest

class TestFail(unittest.TestCase):
    def testPass(self):
      self.assertTrue(True)
      self.assertEquals(2 + 2, 4)


    def testFail(self):
      self.fail("Planned failure")

    def testMix(self):
       self.assertTrue(True)
       self.fail("Failure in mixed case")



if __name__ == '__main__':
   unittest.main()