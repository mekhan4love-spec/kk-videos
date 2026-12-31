import sys,os;sys.path.insert(0,os.environ['FILM'])
from film import *
for t in sys.argv[2:]: cv2.imwrite(f'{sys.argv[1]}_{t}.jpg',frame(float(t),(540,960),2),[1,88])
