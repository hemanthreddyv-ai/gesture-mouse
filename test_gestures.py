import unittest
from gestures import classify,target,swipe_direction
class Tests(unittest.TestCase):
    def test_idle(self):
        p=[(.5,.5)]*21; p[9]=(.5,.7); p[4]=(.1,.1)
        self.assertEqual(classify(p),'idle')
    def test_left(self):
        p=[(.5,.5)]*21; p[9]=(.5,.7); self.assertEqual(classify(p),'left')
    def test_right(self):
        p=[(.5,.5)]*21; p[9]=(.5,.7); p[8]=(.8,.8); self.assertEqual(classify(p),'right')
    def test_bounds(self):
        p=[(0,0)]*21; self.assertEqual(target(p,1920,1080),(10,10)); p[8]=(1,1); self.assertEqual(target(p,1920,1080),(1910,1070))
    def test_swipes(self):
        for end,direction in [((.7,.5),'right'),((.3,.5),'left'),((.5,.3),'up'),((.5,.7),'down'),((.55,.55),None),((.7,.7),None)]:
            self.assertEqual(swipe_direction((.5,.5),end),direction)
if __name__=='__main__': unittest.main()
